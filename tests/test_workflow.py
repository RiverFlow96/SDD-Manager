import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class WorkflowTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)

    def run_cli(self, *args):
        return subprocess.run([sys.executable, "-m", "sddkit", *map(str,args)],
                              cwd=ROOT, capture_output=True, text=True, encoding="utf-8", env={**os.environ, "PYTHONIOENCODING": "utf-8"})

    def test_parent_conflict_preflight(self):
        (self.root / "docs").write_text("conflict", encoding="utf-8")
        result = self.run_cli("init", self.root)
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse((self.root / "AGENTS.md").exists())

    def test_symlink_parent(self):
        with tempfile.TemporaryDirectory() as outside:
            try:
                (self.root / "docs").symlink_to(outside, target_is_directory=True)
            except OSError:
                self.skipTest("symlinks unavailable")
            self.assertNotEqual(self.run_cli("init", self.root).returncode, 0)
            self.assertEqual(list(Path(outside).iterdir()), [])

    def test_corrupt_marker(self):
        self.assertEqual(self.run_cli("init", self.root).returncode, 0)
        (self.root / "docs/sdd/.sdd-workflow-kit-version").write_bytes(b"\xff")
        result = self.run_cli("check", self.root)
        self.assertNotEqual(result.returncode, 0)
        self.assertNotIn("Traceback", result.stderr)

    def test_local_policy_and_update_conflict(self):
        self.assertEqual(self.run_cli("init", self.root).returncode, 0)
        policy = self.root / "docs/sdd/project-policy.md"
        policy.write_text("local policy", encoding="utf-8")
        self.assertEqual(self.run_cli("check", self.root).returncode, 0)
        self.assertEqual(self.run_cli("update", self.root, "--dry-run").returncode, 0)
        managed = self.root / "docs/sdd/methodology.md"
        managed.write_text("custom methodology", encoding="utf-8")
        self.assertNotEqual(self.run_cli("update", self.root).returncode, 0)
        self.assertEqual(managed.read_text(encoding="utf-8"), "custom methodology")
        self.assertEqual(policy.read_text(encoding="utf-8"), "local policy")

    def test_generation_and_validation(self):
        self.assertEqual(self.run_cli("init", self.root).returncode, 0)
        args = ("new", "my-feature", "--target", self.root)
        self.assertEqual(self.run_cli(*args).returncode, 0)
        self.assertNotEqual(self.run_cli(*args).returncode, 0)
        self.assertEqual(self.run_cli("validate", self.root).returncode, 0)
        self.assertNotEqual(self.run_cli("validate", self.root, "--phase", "ready").returncode, 0)
        tasks = self.root / "docs/sdd/changes/001-my-feature/tasks.md"
        tasks.write_text(tasks.read_text(encoding="utf-8").replace("[IDs or none]", "T-001"), encoding="utf-8")
        self.assertNotEqual(self.run_cli("validate", self.root).returncode, 0)

    def test_agent_templates_match(self):
        self.assertEqual((ROOT / "templates/project/AGENTS.md").read_bytes(),
                         (ROOT / "templates/project/CLAUDE.md").read_bytes())
