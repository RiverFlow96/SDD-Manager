"""Command line interface."""
import argparse
import sys
from pathlib import Path

from . import installer
from .workflow import new, validate, status


def main(argv=None):
    parser = argparse.ArgumentParser(prog="sdd")
    sub = parser.add_subparsers(dest="command", required=True)
    for command in ("init", "check", "update", "status", "validate"):
        p = sub.add_parser(command)
        p.add_argument("target", nargs="?", default=".")
        if command == "init":
            p.add_argument("--interactive", action="store_true")
        if command == "update":
            p.add_argument("--dry-run", action="store_true")
        if command == "validate":
            p.add_argument("--change")
            p.add_argument("--phase", choices=("draft", "ready", "done"), default="draft")
    p = sub.add_parser("new")
    p.add_argument("name")
    p.add_argument("--target", default=".")
    args = parser.parse_args(argv)
    root = Path(args.target).expanduser().resolve()
    if not root.is_dir():
        parser.error("target must be an existing directory: " + str(root))
    try:
        if args.command == "init":
            overrides = {}
            if args.interactive:
                from .workflow import interactive_policy
                overrides["docs/sdd/project-policy.md"] = interactive_policy()
            return installer.initialize(root, overrides)
        if args.command == "check":
            return installer.check(root)
        if args.command == "update":
            return installer.update(root, args.dry_run)
        if args.command == "new":
            return new(root, args.name)
        if args.command == "validate":
            return validate(root, args.change, args.phase)
        return status(root)
    except (OSError, ValueError, EOFError) as exc:
        print("ERROR: " + str(exc), file=sys.stderr)
        return 1
