"""Include canonical kit resources in wheels without maintaining duplicate copies."""
from pathlib import Path
from shutil import copyfile

from setuptools import setup
from setuptools.command.build_py import build_py

ROOT = Path(__file__).resolve().parent

class BuildResources(build_py):
    def run(self):
        super().run()
        for relative in (
            "VERSION", "LICENSE", "docs/methodology.md",
            "docs/templates/spec.md", "docs/templates/plan.md", "docs/templates/tasks.md",
            "templates/project/AGENTS.md", "templates/project/CLAUDE.md",
            "templates/project/docs/sdd/project-policy.md",
        ):
            destination = Path(self.build_lib) / "sddkit/resources" / relative
            destination.parent.mkdir(parents=True, exist_ok=True)
            copyfile(ROOT / relative, destination)

setup(cmdclass={"build_py": BuildResources})
