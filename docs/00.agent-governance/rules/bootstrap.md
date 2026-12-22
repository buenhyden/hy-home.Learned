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

## Lazy-Loading Sequence

1. `docs/README.md`
2. Relevant PRD or Spec
3. `rules/pre-task-checklist.md`, using `rules/persona.md` for its persona and scope items
4. Matching `scopes/*.md`
5. Matching `providers/*.md`, unless the root entrypoint already imports it (`CLAUDE.md` does)

For the purpose, inputs, and template of each numbered `docs/` stage, see `docs-lifecycle-matrix.md`.

## Mandatory Gates

- Before edits: run checklist sections in `pre-task-checklist.md`.
- Before completion: run the checks that the touched files require. For governance edits, also run `path-validation.md` and `quality-standards.md`.
- Before Git operations that change the repository, such as commits: follow `git-workflow.md`.
