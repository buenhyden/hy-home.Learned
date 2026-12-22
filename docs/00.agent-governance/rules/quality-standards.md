# Governance Quality Standards

Use these checks before completing governance tasks.

## Required Checks

- Verify active `docs/00.agent-governance/` structure and routing order.
- Confirm `pre-task-checklist.md` gates were followed, unless the change is small as defined in `bootstrap.md`.
- Run the `path-validation.md` command. It covers stale paths, broken links, Korean text, line budgets, and `CLAUDE.md` imports.
- Review README accuracy after structural or navigation changes.

## Repository Reality Checks

Governance references must agree with:

- `pyproject.toml`
- `.pre-commit-config.yaml`
- `.github/workflows/ci.yml`
- current repository tree

## Provider Checks

- `CLAUDE.md` must import `AGENTS.md` and `providers/claude.md`.
- Provider notes must not duplicate repository-wide governance rules.

## Line-Budget Guidance

- `AGENTS.md`: keep concise, at most 80 lines
- `CLAUDE.md`: thin shim, at most 40 lines
