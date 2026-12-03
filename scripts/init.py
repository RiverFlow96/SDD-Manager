#!/usr/bin/env python3
"""Install or inspect the SDD Workflow Kit files in a project."""
from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CURRENT_VERSION = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
FILES = (
    (ROOT / "docs/methodology.md", Path("docs/sdd/methodology.md")),
    (ROOT / "templates/project/AGENTS.md", Path("AGENTS.md")),
    (ROOT / "templates/project/CLAUDE.md", Path("CLAUDE.md")),
    (ROOT / "templates/project/docs/sdd/project-policy.md", Path("docs/sdd/project-policy.md")),
    (ROOT / "docs/templates/spec.md", Path("docs/sdd/templates/spec.md")),
    (ROOT / "docs/templates/plan.md", Path("docs/sdd/templates/plan.md")),
    (ROOT / "docs/templates/tasks.md", Path("docs/sdd/templates/tasks.md")),
    (ROOT / "LICENSE", Path("docs/sdd/LICENSE-APACHE-2.0")),
)
VERSION_DESTINATION = Path("docs/sdd/.sdd-workflow-kit-version")


def check_installation(target: Path) -> int:
    """Report whether installed files match this kit version; never writes."""
    problems = 0
    marker = target / VERSION_DESTINATION

    if not marker.is_file() or marker.is_symlink():
        print(f"MISSING: {VERSION_DESTINATION} (kit has not been initialized)")
        problems += 1
    else:
        installed_version = marker.read_text(encoding="utf-8").strip()
        if installed_version == CURRENT_VERSION:
            print(f"Version: {installed_version} (current)")
        else:
            print(f"Version: {installed_version} installed; {CURRENT_VERSION} available")
            problems += 1

    for source, relative_destination in FILES:
        destination = target / relative_destination
        if not destination.exists() and not destination.is_symlink():
            print(f"MISSING: {relative_destination}")
            problems += 1
        elif destination.is_symlink() or not destination.is_file():
            print(f"CONFLICT: {relative_destination} is not a regular file")
            problems += 1
        elif destination.read_bytes() == source.read_bytes():
            print(f"CURRENT: {relative_destination}")
        else:
            print(f"DIFFERS: {relative_destination} (locally changed or from another kit version)")
            problems += 1

    if problems:
        print("Review the reported files manually; the kit does not overwrite local changes.")
        return 1

    print("Installation matches this kit version.")
    return 0


def initialize(target: Path) -> int:
    """Copy starter files that are absent and preserve all existing files."""
    created: list[Path] = []
    preserved: list[Path] = []

    for source, relative_destination in FILES:
        destination = target / relative_destination
        if destination.exists() or destination.is_symlink():
            preserved.append(relative_destination)
            continue
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, destination)
        created.append(relative_destination)

    marker = target / VERSION_DESTINATION
    if marker.exists() or marker.is_symlink():
        preserved.append(VERSION_DESTINATION)
    else:
        marker.parent.mkdir(parents=True, exist_ok=True)
        marker.write_text(f"{CURRENT_VERSION}\n", encoding="utf-8")
        created.append(VERSION_DESTINATION)

    print(f"Initialized SDD Workflow Kit {CURRENT_VERSION} in {target}")
    for path in created:
        print(f"created: {path}")
    for path in preserved:
        print(f"preserved existing file: {path}")
    if preserved:
        print("Review preserved files and merge updates manually where needed.")
    print("Run this command with --check to inspect the installation without changing it.")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target", type=Path, help="Existing project directory")
    parser.add_argument(
        "--check",
        action="store_true",
        help="Check the installation without writing or overwriting files",
    )
    args = parser.parse_args()
    target = args.target.expanduser().resolve()
    if not target.is_dir():
        parser.error(f"target must be an existing directory: {target}")

    if args.check:
        return check_installation(target)
    return initialize(target)


if __name__ == "__main__":
    sys.exit(main())
