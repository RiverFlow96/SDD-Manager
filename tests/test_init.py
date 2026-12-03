from __future__ import annotations

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INITIALIZER = ROOT / "scripts" / "init.py"
VERSION = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
EXPECTED_FILES = (
    Path("docs/sdd/methodology.md"),
    Path("AGENTS.md"),
    Path("CLAUDE.md"),
    Path("docs/sdd/project-policy.md"),
    Path("docs/sdd/templates/spec.md"),
    Path("docs/sdd/templates/plan.md"),
    Path("docs/sdd/templates/tasks.md"),
    Path("docs/sdd/LICENSE-APACHE-2.0"),
    Path("docs/sdd/.sdd-workflow-kit-version"),
)


class InitializerTests(unittest.TestCase):
    def run_initializer(self, target: Path, *, check: bool = False) -> subprocess.CompletedProcess[str]:
        command = [sys.executable, str(INITIALIZER)]
        if check:
            command.append("--check")
        command.append(str(target))
        return subprocess.run(command, capture_output=True, text=True, check=False)

    def test_initializes_files_license_and_version(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            target = Path(temporary_directory)
            result = self.run_initializer(target)

            self.assertEqual(result.returncode, 0, result.stderr)
            for relative_path in EXPECTED_FILES:
                self.assertTrue((target / relative_path).is_file(), relative_path)
            self.assertEqual(
                (target / "docs/sdd/LICENSE-APACHE-2.0").read_bytes(),
                (ROOT / "LICENSE").read_bytes(),
            )
            self.assertEqual(
                (target / "docs/sdd/.sdd-workflow-kit-version").read_text(encoding="utf-8").strip(),
                VERSION,
            )

    def test_preserves_existing_files(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            target = Path(temporary_directory)
            agents_file = target / "AGENTS.md"
            agents_file.write_text("custom instructions\n", encoding="utf-8")

            result = self.run_initializer(target)

            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(agents_file.read_text(encoding="utf-8"), "custom instructions\n")
            self.assertIn("preserved existing file: AGENTS.md", result.stdout)

    def test_second_initialization_preserves_files_and_version(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            target = Path(temporary_directory)
            self.run_initializer(target)
            marker = target / "docs/sdd/.sdd-workflow-kit-version"
            marker.write_text("0.1.0\n", encoding="utf-8")

            result = self.run_initializer(target)

            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(marker.read_text(encoding="utf-8"), "0.1.0\n")
            self.assertIn("preserved existing file: docs/sdd/.sdd-workflow-kit-version", result.stdout)

    def test_check_reports_current_installation(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            target = Path(temporary_directory)
            self.run_initializer(target)
            before = {
                path.relative_to(target): path.read_bytes()
                for path in target.rglob("*")
                if path.is_file()
            }

            result = self.run_initializer(target, check=True)

            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn(f"Version: {VERSION} (current)", result.stdout)
            self.assertIn("Installation matches this kit version.", result.stdout)
            after = {
                path.relative_to(target): path.read_bytes()
                for path in target.rglob("*")
                if path.is_file()
            }
            self.assertEqual(after, before)

    def test_check_reports_changed_missing_and_old_version_files(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            target = Path(temporary_directory)
            self.run_initializer(target)
            (target / "AGENTS.md").write_text("custom instructions\n", encoding="utf-8")
            (target / "docs/sdd/templates/plan.md").unlink()
            (target / "docs/sdd/.sdd-workflow-kit-version").write_text("0.1.0\n", encoding="utf-8")

            result = self.run_initializer(target, check=True)

            self.assertEqual(result.returncode, 1)
            self.assertIn("Version: 0.1.0 installed; " + VERSION + " available", result.stdout)
            self.assertIn("DIFFERS: AGENTS.md", result.stdout)
            self.assertIn("MISSING: docs/sdd/templates/plan.md", result.stdout)
            self.assertIn("Review the reported files manually", result.stdout)

    def test_rejects_a_nonexistent_target(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            target = Path(temporary_directory) / "missing"

            result = self.run_initializer(target)

            self.assertEqual(result.returncode, 2)
            self.assertIn("target must be an existing directory", result.stderr)


if __name__ == "__main__":
    unittest.main()
