# Pre-Task Checklist

This checklist is mandatory before implementation work, as `bootstrap.md` requires. Small changes, as defined there, are exempt.

## Phase 1: Pre-Task Gate

- [ ] Confirm goal, scope, and success criteria.
- [ ] Identify the active persona via `persona.md`.
- [ ] Identify one active scope file in `scopes/`.
- [ ] Confirm traceability anchors:
  - [ ] Requirement anchor in `docs/01.prd/` or contract anchor in `docs/04.specs/`
  - [ ] Execution plan in `docs/05.plans/`, with evidence in `docs/06.tasks/`
- [ ] Confirm language policy for touched files.
- [ ] Load only the minimum required governance files.

## Phase 2: During-Task Gate

- [ ] Re-check whether changed structure requires README synchronization.
- [ ] Re-check path references when adding or moving links.
- [ ] Keep provider-specific details in `providers/`, not in root files.
- [ ] Keep root entrypoint files thin.

## Phase 3: Pre-Completion Gate

For every task:

- [ ] Run the checks that the touched files require.
- [ ] Verify updated docs reflect final completed structure.

For governance edits, also:

- [ ] Run stale-path and broken-link checks from `path-validation.md`.
- [ ] Verify no Korean text exists in `docs/00.agent-governance/`.
- [ ] Verify the `CLAUDE.md` import chain is valid.
- [ ] Verify root line-budget guidance in `quality-standards.md`.
