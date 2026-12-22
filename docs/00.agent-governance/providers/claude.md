# Claude Provider Notes

This file contains Claude Code-specific runtime behavior only.

## Core Behavior

- By default, when a `CLAUDE.md` exists, Claude Code does not load `AGENTS.md` by itself. The `@AGENTS.md` import is what loads it here, so keep that import.
- Use a thin repository shim in `CLAUDE.md`:
  - `@AGENTS.md`
  - `@./docs/00.agent-governance/providers/claude.md`
- Keep project `CLAUDE.md` within the line budget in `../rules/quality-standards.md` (<= 40 lines).

## Loading And Modularity

- `@path` imports are expanded and loaded together with the `CLAUDE.md` that references them.
- For larger rule sets, prefer path-scoped files under `.claude/rules/`.
- Subdirectory `CLAUDE.md` files are loaded on demand when Claude reads files in those areas.

## Governance Boundary

- Keep repository-wide governance in `AGENTS.md` and `docs/00.agent-governance/rules/`.
- Keep this file limited to Claude-specific behavior and caveats.
