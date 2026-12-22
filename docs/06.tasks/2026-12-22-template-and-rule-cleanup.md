# Task: Template And Rule Cleanup

## Overview (KR)

이 문서는 템플릿과 규칙 정리 작업의 실행 결과와 검증 증거를 기록한다.

## Inputs

- **Parent Spec**: [Agent Governance Refactor Spec](../04.specs/00-agent-governance-refactor/spec.md)
- **Parent Plan**: [Template And Rule Cleanup Plan](../05.plans/2026-12-22-template-and-rule-cleanup-plan.md)

## Task Table

| Task ID | Description | Type | Parent Plan / Phase | Validation / Evidence | Owner | Status |
| --- | --- | --- | --- | --- | --- | --- |
| T-001 | Keep one title in five templates | doc | PLN-001 | VAL-PLN-002 | buenhyden | Done |
| T-002 | Merge repeated template sections | doc | PLN-002 | VAL-PLN-002 | buenhyden | Done |
| T-003 | Add the sections that stage READMEs require | doc | PLN-003 | Compared with the stage READMEs and `docs-lifecycle-matrix.md` | buenhyden | Done |
| T-004 | Rewrite the README template and merge the template lists | doc | PLN-004 | VAL-PLN-002: every template is in the table | buenhyden | Done |
| T-005 | Apply the revised templates to the March 2026 records | doc | PLN-005 | VAL-PLN-001 | buenhyden | Done |
| T-006 | Correct the guide and runbook READMEs | doc | PLN-006 | Compared with the templates | buenhyden | Done |
| T-007 | Remove repeated content from the bootstrap | doc | PLN-007 | VAL-PLN-001 | buenhyden | Done |
| T-008 | Record the branch, merge, and commit message rules | doc | PLN-008 | Pull requests #70, #72, and #73 were merged with merge commits | buenhyden | Done |
| T-009 | Remove unread settings and leftover ignore entries | ops | PLN-009 | VAL-PLN-003; `docstr-coverage` reads `.docstr.yaml` only | buenhyden | Done |
| T-010 | Update the commitizen hook | ops | PLN-010 | VAL-PLN-003 | buenhyden | Done |
| T-011 | Correct the feature request form | ops | PLN-011 | VAL-PLN-003 | buenhyden | Done |
| T-012 | Relax two ruff rules for tests | test | PLN-012 | VAL-PLN-003: before the change, ruff failed on `assert add(1, 2) == 3` | buenhyden | Done |

## Verification Summary

- **VAL-PLN-001**: No stale paths, no Korean text in `docs/00.agent-governance/`, no broken links in any Markdown file. `AGENTS.md` has 41 lines and `CLAUDE.md` has 2.
- **VAL-PLN-002**: Each template has one H1 and no repeated heading at the same level.
- **VAL-PLN-003**: Both stages passed or had no files to check, and passed again with a sample module, a test in both `TIL/` and `tests/`, and a shell script. The updated commit-msg hook accepted a valid message and rejected an invalid one.
