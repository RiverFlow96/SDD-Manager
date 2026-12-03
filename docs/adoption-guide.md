# Adopt the kit in other projects and teams

## Install from GitHub

The repository is public. With Git installed, clone the kit and run the initializer against an existing project directory.

Linux/macOS:

```bash
git clone https://github.com/RiverFlow96/sdd-workflow-kit.git
cd sdd-workflow-kit
python3 scripts/init.py /path/to/repository
```

Windows PowerShell:

```powershell
git clone https://github.com/RiverFlow96/sdd-workflow-kit.git
cd sdd-workflow-kit
py scripts/init.py "C:\path\to\repository"
```

You can also download the repository ZIP. After the kit is on the machine, the initializer does not need a network connection.

## Configure the target project

1. Review the created files and complete `docs/sdd/project-policy.md` with the project's approved rules.
2. Read `docs/sdd/methodology.md` and adapt its gates to the work's size and risk.
3. Use the templates in `docs/sdd/templates/` for each change.
4. If `AGENTS.md` or `CLAUDE.md` already existed, the initializer preserves them. Merge instructions manually and resolve conflicts before using agents.
5. Commit the target project's files through its normal workflow. SDD Workflow Kit does not create commits or issues.

## Inspect an installation

Run the diagnostic from a cloned kit directory:

```bash
python3 scripts/init.py --check /path/to/repository
```

It reports the installed kit version and missing or differing files. It never writes to the target project. A difference may be a local edit or a file from another kit version, so review it before updating.

## Update an installation

Initialization does not overwrite files. To update an installation, compare the target files with the new kit version, apply changes through review, and preserve local decisions. Do not copy over modified documents blindly. The `.sdd-workflow-kit-version` marker records the version initially installed; the initializer does not change it on subsequent runs.

## Agent-specific variations

Use files that a host discovers natively only after checking its current documentation. If a host needs separate instructions, have them point to the local methodology and policy. Do not require symbolic links: some systems, packaging tools, and clones do not preserve them consistently.
