#!/usr/bin/env python3
"""Compatibility entry point for the SDD kit."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from sddkit.cli import main

if __name__ == "__main__":
    args = sys.argv[1:]
    sys.exit(main(["check" if "--check" in args else "init"] +
                  [arg for arg in args if arg != "--check"]))
