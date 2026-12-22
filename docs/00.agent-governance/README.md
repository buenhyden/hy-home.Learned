# AI Agent Governance Hub

This directory is the canonical governance hub for AI agents in this repository.

## Directory Structure

- `rules/`: bootstrap, checklist gates, persona routing, documentation protocol, quality checks
- `scopes/`: task-layer instructions by execution domain
- `providers/`: provider-specific runtime notes for Claude
- `memory/`: optional reusable memory templates

## Mandatory Load Order

Follow the Lazy-Loading Sequence in `rules/bootstrap.md`. It is the only definition of the load order.

## Matrix And Validation Entry Points

- Use `rules/docs-lifecycle-matrix.md` for a unified `00~11` docs stage contract.
- Use `rules/path-validation.md` to validate stale paths and broken references.
- Use `rules/quality-standards.md` as the final completion gate for governance work.

## Compliance Rules

- Anchor implementation or documentation changes to `docs/01.prd/` or `docs/04.specs/`, except small changes as defined in `rules/bootstrap.md`.
- Keep execution plans in `docs/05.plans/` and record evidence in `docs/06.tasks/`.
- Keep active governance documents in this directory English-only.
- Update affected README files when navigation, structure, or responsibilities change.

## Language Policy

- Human-facing root guidance: Korean
- AI-facing governance and technical operating docs: English
