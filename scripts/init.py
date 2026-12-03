#!/usr/bin/env python3
"""Install the SDD Workflow Kit project starter without overwriting files."""
from __future__ import annotations

import argparse
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FILES = (
    (ROOT / "docs/methodology.md", Path("docs/sdd/methodology.md")),
    (ROOT / "templates/project/AGENTS.md", Path("AGENTS.md")),
    (ROOT / "templates/project/CLAUDE.md", Path("CLAUDE.md")),
    (ROOT / "templates/project/docs/sdd/project-policy.md", Path("docs/sdd/project-policy.md")),
    (ROOT / "docs/templates/spec.md", Path("docs/sdd/templates/spec.md")),
    (ROOT / "docs/templates/plan.md", Path("docs/sdd/templates/plan.md")),
    (ROOT / "docs/templates/tasks.md", Path("docs/sdd/templates/tasks.md")),
)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target", type=Path, help="Existing project directory")
    args = parser.parse_args()
    target = args.target.expanduser().resolve()
    if not target.is_dir():
        parser.error(f"target must be an existing directory: {target}")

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

    print(f"Initialized SDD guidance in {target}")
    for path in created:
        print(f"created: {path}")
    for path in preserved:
        print(f"preserved existing file: {path}")
    if preserved:
        print("Review existing instructions and merge SDD guidance manually where needed.")
    print("Configure approval gates, tracker, and verification commands for this project.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
