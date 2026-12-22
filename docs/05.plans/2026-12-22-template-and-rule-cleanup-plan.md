# Template And Rule Cleanup Plan

## Overview (KR)

이 문서는 문서 템플릿의 중복된 제목과 섹션을 정리하고, 그 템플릿을 쓴 문서와 거버넌스 규칙, 남은 도구 설정을 맞추는 실행 계획서다. 저장소 소유자가 2026-12-22에 요청했다.

## Context

A fourth prompt audit found templates that repeated their own title or sections, templates that lacked sections their stage README requires, a README template that no README in the repository follows, and settings that no tool reads.

## Goals & In-Scope

- **Goals**: Each template states each thing once and agrees with its stage README, and documents that use it follow it.
- **In Scope**: The files listed in Work Breakdown. The owner's request covers the existing documents in `docs/01~99/` that this plan edits.

## Non-Goals & Out-of-Scope

- **Non-goals**: Changing what the completed March 2026 records decided.
- **Out of Scope**: Package updates in `uv.lock`, which Dependabot proposes after its 7-day cooldown.

## Work Breakdown

| Task | Description | Files / Docs Affected | Validation Criteria |
| --- | --- | --- | --- |
| PLN-001 | Keep one title in the PRD, ARD, plan, spec, and incident templates | `docs/99.templates/` | VAL-PLN-002 |
| PLN-002 | Merge repeated sections: verification, failure handling, and agent design in the spec template; rules and types in the task template; parent links in the data model template; agent metadata in the postmortem template, which links to the incident that holds it | `docs/99.templates/`, `docs/04.specs/README.md`, `docs/06.tasks/README.md` | No section repeats another |
| PLN-003 | Add the sections that stage READMEs require: acceptance criteria in the PRD template, and preconditions and escalation in the runbook template | `docs/99.templates/` | Templates agree with the stage READMEs and `docs-lifecycle-matrix.md` |
| PLN-004 | Rewrite the README template to match the READMEs in this repository, and merge the two template lists into one table | `readme.template.md`, `README.md` in `docs/99.templates/` | The table names every template |
| PLN-005 | Apply the revised templates to the March 2026 records, and turn their path text into links | `docs/01.prd/`, `docs/04.specs/`, `docs/05.plans/` | VAL-PLN-001 |
| PLN-006 | Keep one guide file name rule, and match the runbook references to the template | `docs/07.guides/README.md`, `docs/09.runbooks/README.md` | Each README agrees with its template |
| PLN-007 | Remove the taxonomy table and flow from the bootstrap; `AGENTS.md` and `docs/README.md`, which agents read first, already state them | `rules/bootstrap.md` | VAL-PLN-001 |
| PLN-008 | Record the branch, merge commit, and commit message rules that the owner uses | `rules/git-workflow.md` | Matches the merge history and the `commit-msg` hook |
| PLN-009 | Remove the `docstr-coverage` settings, which the tool does not read, and leftover ignore entries for JavaScript tools | `pyproject.toml`, `.gitignore`, `.prettierignore`, `.markdownlint-cli2.yaml` | VAL-PLN-003 |
| PLN-010 | Update the commitizen hook to v4.21.0 | `.pre-commit-config.yaml` | VAL-PLN-003 |
| PLN-011 | Ask for a PRD or spec link, as `AGENTS.md` does, instead of a PRD or ARD link | `.github/ISSUE_TEMPLATE/feature_request.yml` | VAL-PLN-003 |
| PLN-012 | Let tests use `assert` and literal values, including unit tests next to their source in `TIL/`, where `tests/README.md` puts them | `pyproject.toml` | VAL-PLN-003 with one sample test in each location |

Rule paths are under `docs/00.agent-governance/`.

## Verification Plan

| ID | Level | Description | Command / How to Run | Pass Criteria |
| --- | --- | --- | --- | --- |
| VAL-PLN-001 | Governance | Stale path, language, line budget, and link checks, with the link check extended to every Markdown file | Commands in `docs/00.agent-governance/rules/path-validation.md` | Its pass criteria |
| VAL-PLN-002 | Structural | One H1 and no repeated heading at the same level in each template | Script that reads headings outside code blocks | No finding |
| VAL-PLN-003 | Repository | All hooks on a scratch clone, with and without sample Python, test, and shell files | `pre-commit run --all-files` with `--hook-stage pre-commit` and `--hook-stage pre-push`, and `cz check` | All hooks pass |

## Risks & Mitigations

| Risk | Impact | Mitigation |
| --- | --- | --- |
| A new spec needs agent details and has no `agent-design.md` | Low | The spec template links to it, and `docs/04.specs/README.md` lists what it must contain |

## Completion Criteria

- [x] Scoped work completed
- [x] Verification passed
- [x] Required docs updated

## Related Documents

- **Spec**: [Agent Governance Refactor Spec](../04.specs/00-agent-governance-refactor/spec.md) (completed record that defined the current governance structure)
- **Tasks**: [Template And Rule Cleanup Tasks](../06.tasks/2026-12-22-template-and-rule-cleanup.md)
