"""Installation and conservative lifecycle management."""
from __future__ import annotations

import hashlib
import json
import os
import stat
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if not (ROOT / "VERSION").is_file():
    ROOT = Path(__file__).resolve().parent / "resources"
VERSION = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
MARKER = "docs/sdd/.sdd-workflow-kit-version"
MANIFEST = "docs/sdd/.sdd-workflow-kit.json"
FILES = {
    "docs/sdd/methodology.md": "docs/methodology.md",
    "AGENTS.md": "templates/project/AGENTS.md",
    "CLAUDE.md": "templates/project/CLAUDE.md",
    "docs/sdd/project-policy.md": "templates/project/docs/sdd/project-policy.md",
    "docs/sdd/templates/spec.md": "docs/templates/spec.md",
    "docs/sdd/templates/plan.md": "docs/templates/plan.md",
    "docs/sdd/templates/tasks.md": "docs/templates/tasks.md",
    "docs/sdd/LICENSE-APACHE-2.0": "LICENSE",
}
LOCAL = {"AGENTS.md", "CLAUDE.md", "docs/sdd/project-policy.md"}


def digest(data):
    return hashlib.sha256(data).hexdigest()


def safe_path(root, relative):
    """Reject symlinks, junctions/reparse points and incompatible parents."""
    rel = Path(relative)
    if rel.is_absolute() or ".." in rel.parts or rel.drive:
        raise ValueError("Unsafe relative path: " + str(relative))
    path = root
    for i, part in enumerate(rel.parts):
        path = path / part
        try:
            info = path.lstat()
        except FileNotFoundError:
            continue
        if stat.S_ISLNK(info.st_mode) or getattr(info, "st_file_attributes", 0) & 0x400:
            raise ValueError("Link/reparse point not allowed: " + str(path))
        if i < len(rel.parts) - 1 and not stat.S_ISDIR(info.st_mode):
            raise ValueError("Parent is not a directory: " + str(path))
        if i == len(rel.parts) - 1 and not stat.S_ISREG(info.st_mode):
            raise ValueError("Destination is not a regular file: " + str(path))
    return path


def sources():
    return {dest: (ROOT / src).read_bytes() for dest, src in FILES.items()}


def read_manifest(root):
    path = safe_path(root, MANIFEST)
    if not path.exists():
        return {}
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or not isinstance(data.get("hashes"), dict):
        raise ValueError("Invalid installation manifest")
    if not isinstance(data.get("version"), str):
        raise ValueError("Invalid manifest version")
    for key, value in data["hashes"].items():
        if key not in FILES or not isinstance(value, str) or len(value) != 64 or any(c not in "0123456789abcdef" for c in value):
            raise ValueError("Invalid manifest hash")
    return data


def manifest_bytes(hashes, version=VERSION):
    return (json.dumps({"version": version, "hashes": hashes},
                       indent=2, sort_keys=True) + "\n").encode()


def transact(root, changes):
    """Preflight, exclusive creation, and best-effort rollback on ordinary errors.

    Assumes no concurrent external edits; not a crash-safe transaction.
    """
    originals = {}
    for relative in changes:
        path = safe_path(root, relative)
        originals[relative] = path.read_bytes() if path.exists() else None
    written = []
    directories = []
    try:
        for relative, content in changes.items():
            path = safe_path(root, relative)
            missing = []
            parent = path.parent
            while not parent.exists():
                missing.append(parent)
                parent = parent.parent
            for directory in reversed(missing):
                directory.mkdir()
                directories.append(directory)
            if originals[relative] is None:
                with path.open("xb") as stream:
                    written.append(relative)
                    stream.write(content)
            else:
                if path.read_bytes() != originals[relative]:
                    raise ValueError("Concurrent change: " + relative)
                import tempfile
                fd, temporary = tempfile.mkstemp(prefix=".sdd-", dir=path.parent)
                try:
                    with os.fdopen(fd, "wb") as stream:
                        stream.write(content)
                    os.chmod(temporary, stat.S_IMODE(path.stat().st_mode))
                    os.replace(temporary, path)
                    written.append(relative)
                finally:
                    if os.path.exists(temporary):
                        os.unlink(temporary)
    except (OSError, ValueError):
        for relative in reversed(written):
            path = safe_path(root, relative)
            if originals[relative] is None:
                path.unlink()
            else:
                path.write_bytes(originals[relative])
        for directory in reversed(directories):
            directory.rmdir()
        raise


def initialize(root, overrides=None):
    content = sources()
    content.update(overrides or {})
    old = read_manifest(root)
    hashes = dict(old.get("hashes", {}))
    changes = {}
    for relative, data in content.items():
        path = safe_path(root, relative)
        if path.exists():
            print("preserved existing file: " + relative)
            if relative not in hashes and path.read_bytes() == data:
                hashes[relative] = digest(data)
        else:
            changes[relative] = data
            hashes[relative] = digest(data)
    marker = safe_path(root, MARKER)
    if not marker.exists():
        changes[MARKER] = (VERSION + "\n").encode()
    else:
        marker.read_text(encoding="utf-8")
        print("preserved existing file: " + MARKER)
    if not old:
        changes[MANIFEST] = manifest_bytes(hashes, marker.read_text(encoding="utf-8").strip() if marker.exists() else VERSION)
    elif hashes != old["hashes"]:
        changes[MANIFEST] = manifest_bytes(hashes, old["version"])
    transact(root, changes)
    for relative in changes:
        print("created/recorded: " + relative)
    print("Initialized SDD Workflow Kit " + VERSION + " in " + str(root))
    return 0


def check(root):
    problems = 0
    marker = safe_path(root, MARKER)
    installed = marker.read_text(encoding="utf-8").strip() if marker.exists() else None
    if installed == VERSION:
        print("Version: " + VERSION + " (current)")
    else:
        print("Version: " + str(installed) + " installed; " + VERSION + " available")
        problems += 1
    read_manifest(root)
    for relative, data in sources().items():
        path = safe_path(root, relative)
        if not path.exists():
            print("MISSING: " + relative)
            problems += 1
        elif path.read_bytes() == data:
            print("CURRENT: " + relative)
        elif relative in LOCAL:
            print("LOCAL: " + relative)
        else:
            print("DIFFERS: " + relative)
            problems += 1
    if problems:
        print("Review the reported files manually; the kit does not overwrite local changes.")
    else:
        print("Installation matches this kit version.")
    return int(bool(problems))


def update(root, dry_run=False):
    old = read_manifest(root)
    hashes = dict(old.get("hashes", {}))
    changes = {}
    conflicts = []
    marker = safe_path(root, MARKER)
    if marker.exists():
        marker.read_text(encoding="utf-8")
    for relative, data in sources().items():
        path = safe_path(root, relative)
        if relative in LOCAL and path.exists():
            continue
        if path.exists():
            current = digest(path.read_bytes())
            if current == digest(data):
                hashes[relative] = current
                continue
            if hashes.get(relative) != current:
                conflicts.append(relative)
                continue
        changes[relative] = data
        hashes[relative] = digest(data)
    for relative in conflicts:
        print("CONFLICT (preserved): " + relative)
    for relative in changes:
        print("UPDATE: " + relative)
    if conflicts:
        print("No files updated; resolve conflicts first.")
        return 1
    changes[MARKER] = (VERSION + "\n").encode()
    changes[MANIFEST] = manifest_bytes(hashes)
    if not dry_run:
        transact(root, changes)
    print("Dry run; no changes." if dry_run else "Update complete.")
    return 0
