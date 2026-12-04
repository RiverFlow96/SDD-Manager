<div align="center">

# SDD Workflow Kit

### A portable SDD workflow for projects and coding agents

Turn ideas into specifications, plans, and verifiable tasks. Add the workflow to other repositories without extra dependencies or global agent configuration.

[![Apache-2.0](https://img.shields.io/badge/license-Apache--2.0-blue.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/python-3.9%2B-3776AB.svg)](https://www.python.org/)
![Markdown](https://img.shields.io/badge/docs-Markdown-333333.svg)

</div>

---

## SDD workflow

```mermaid
flowchart TD
    A[Request] --> B[Specification]
    B --> C[Planning]
    C --> D[Tasks]
    D --> E[Authorized execution]
    E --> F[Verification]
    F --> G[Completion]
```

See the [canonical workflow](docs/methodology.md) for gates and scope changes.

SDD Workflow Kit provides the workflow and starter files. Each team defines its own approvals, tracker, verification commands, and technical rules.

## Quick start

You need Git and Python 3.9 or later. Clone the repository and point the initializer to an existing project directory:

```bash
git clone https://github.com/RiverFlow96/sdd-workflow-kit.git
cd sdd-workflow-kit
python3 scripts/init.py /path/to/your-project
```

Check an existing installation without changing it:

```bash
python3 scripts/init.py --check /path/to/your-project
```

On Windows, run these commands in PowerShell:

```powershell
git clone https://github.com/RiverFlow96/sdd-workflow-kit.git
cd sdd-workflow-kit
py scripts/init.py "C:\path\to\your-project"
py scripts/init.py --check "C:\path\to\your-project"
```

The initializer runs locally and is self-contained. It does not need an internet connection after you clone the kit.

## After installation

1. In the target project, complete `docs/sdd/project-policy.md` with its owners, approval gates, tracker, and verification commands.
2. Read `docs/sdd/methodology.md` and adapt it to the project's size and risk.
3. Start each change from `docs/sdd/templates/spec.md`, `plan.md`, and `tasks.md`.
4. Review the agent instructions and manually merge them with any files that already existed.

### Files created

```text
your-project/
├── AGENTS.md                         # only if it did not already exist
├── CLAUDE.md                         # only if it did not already exist
└── docs/sdd/
    ├── methodology.md
    ├── LICENSE-APACHE-2.0           # license for the installed kit files
    ├── .sdd-workflow-kit-version    # installed version
    ├── .sdd-workflow-kit.json       # baseline hashes
    ├── project-policy.md            # complete before use
    └── templates/
        ├── spec.md
        ├── plan.md
        └── tasks.md
```

Existing files are preserved; the initializer never overwrites them. If `AGENTS.md` or `CLAUDE.md` already exists, merge its instructions with the starter files manually.

The read-only diagnostic distinguishes local policy and agent instructions from managed files. A successful explicit update advances the version marker; initialization alone does not.

## CLI

Install from a local checkout with `pipx install .` or run `uvx --from . sdd --help` with uv installed. Registry publication is not required for local installation. See [worked examples](examples/README.md).

From the kit checkout, run `python -m sddkit --help`. Commands: `init`, `check`, `new`, `validate`, `status`, `update`. Example: `python -m sddkit new feature-name --target /path/to/project`. Use `update --dry-run` before updating. Validation checks structure, not human authorization.

## What's included

| Path | Purpose |
|---|---|
| [`docs/methodology.md`](docs/methodology.md) | SDD workflow, working rules, and definition of done |
| [`docs/templates/`](docs/templates/) | Canonical specification, plan, and task templates |
| [`templates/project/`](templates/project/) | Local policy and starter agent instructions |
| [`adapters/`](adapters/README.md) | Connect other agents without duplicating rules |
| [`docs/adoption-guide.md`](docs/adoption-guide.md) | Installation, updates, and team adoption |
| [`scripts/init.py`](scripts/init.py) | Safe initializer that preserves existing files |
| [`tests/test_init.py`](tests/test_init.py) | Automated tests for installation and diagnostics |

## Built to adapt

- **No tracker lock-in:** configure GitHub Issues, Jira, GitLab, or no tracker per project.
- **No global setup:** does not install agents, skills, packages, or services.
- **Shared instructions:** `AGENTS.md` and `CLAUDE.md` point to the local workflow and policy.
- **Portable:** Markdown and the Python standard library; the installed copy works independently of this repository.
- **Human-controlled:** documents approval gates but does not create remote tasks, branches, commits, or deployments automatically.

> Configure each project's domain, technology, security, and governance rules locally. They are not defaults of this kit.

## License

SDD Workflow Kit is available under the **Apache License 2.0**. See [`LICENSE`](LICENSE) and the [official license text](https://www.apache.org/licenses/LICENSE-2.0). The initializer copies the license into `docs/sdd/LICENSE-APACHE-2.0` so it accompanies the installed kit files without replacing the target project's own license.
