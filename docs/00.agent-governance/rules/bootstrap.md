# Agent Bootstrap Governance

This file is the universal routing entrypoint for repository governance.

## Core Rules

- Start from `docs/README.md` and load only the minimum required files.
- Anchor every change to `docs/01.prd/` or `docs/04.specs/`.
- Keep the execution plan in `docs/05.plans/` and record evidence in `docs/06.tasks/`.
- Complete `pre-task-checklist.md` before implementation work.
- Select persona and scope before code or documentation mutations.

## Small-Change Exception

A small change needs no PRD, spec, plan, or evidence document, no `pre-task-checklist.md` pass, and no persona or scope selection. Still run the checks that the touched files require.

- Small: typos, wording that keeps the meaning, formatting, broken links, and stale paths.
- Not small: anything that changes behavior, a rule, a contract, a dependency, or CI. When unsure, treat the change as not small.

## Numeric Taxonomy

| Stage | Path | Purpose |
| --- | --- | --- |
| 00 | `docs/00.agent-governance/` | AI-agent governance |
| 01 | `docs/01.prd/` | Product requirements |
| 02 | `docs/02.ard/` | Architecture references |
| 03 | `docs/03.adr/` | Architecture decisions |
| 04 | `docs/04.specs/` | Technical contracts |
| 05 | `docs/05.plans/` | Execution plans |
| 06 | `docs/06.tasks/` | Task tracking |
| 07 | `docs/07.guides/` | Guides |
| 08 | `docs/08.operations/` | Operational policy |
| 09 | `docs/09.runbooks/` | Runbooks |
| 10 | `docs/10.incidents/` | Incident records |
| 11 | `docs/11.postmortems/` | Postmortems |
| 90 | `docs/90.references/` | Reference material |
| 99 | `docs/99.templates/` | Templates |

## Lazy-Loading Sequence

1. `docs/README.md`
2. Relevant PRD or Spec
3. `rules/pre-task-checklist.md`, using `rules/persona.md` for its persona and scope items
4. Matching `scopes/*.md`
5. Matching `providers/*.md`, unless the root entrypoint already imports it (`CLAUDE.md` does)

## Mandatory Gates

- Before edits: run checklist sections in `pre-task-checklist.md`.
- Before completion: run the checks that the touched files require. For governance edits, also run `path-validation.md` and `quality-standards.md`.
- Before Git operations that change the repository, such as commits: follow `git-workflow.md`.

## Working Flow

`01.prd -> 02.ard/03.adr -> 04.specs -> 05.plans -> 06.tasks -> 07~11`
