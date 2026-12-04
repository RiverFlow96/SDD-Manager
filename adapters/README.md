# Agent adapters

Shared instructions live in `templates/project/AGENTS.md`; the workflow lives in `docs/methodology.md`. Adapters should point to those sources or include a synchronized copy without inventing different gates or permissions.

## Codex and agents that support AGENTS.md

Install `AGENTS.md` in the target repository root. Edit it only to add local instructions, and keep its reference to `docs/sdd/methodology.md`.

## Claude Code

The kit installs `CLAUDE.md` as an equivalent entry point. If the repository already has one, combine the instructions manually instead of overwriting it. Do not install or modify global configuration.

## Other agents

Create a host-specific entry file only after checking its format and precedence in current official documentation. It should link to the methodology and project instructions. The kit does not assume that every host discovers the same filename or interprets links in the same way.

## Preventing drift

When instructions are copied into multiple files, keep normative content aligned and check for differences explicitly. A symbolic link may be convenient on one machine but is not the default because it is less portable across systems.

## Optional hosts

For OpenCode, Copilot, Cursor or Gemini CLI, verify native instruction discovery and precedence against current host documentation. Prefer AGENTS.md where supported; otherwise use a project-local entry point referencing the shared methodology and policy. Never overwrite existing instructions.
