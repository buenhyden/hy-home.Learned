# Task: Governance Rule Alignment

## Overview (KR)

이 문서는 거버넌스 규칙 정렬 작업의 실행 결과와 검증 증거를 기록한다.

## Inputs

- **Parent Spec**: [Agent Governance Refactor Spec](../04.specs/00-agent-governance-refactor/spec.md)
- **Parent Plan**: [Governance Rule Alignment Plan](../05.plans/2026-12-22-governance-rule-alignment-plan.md)

## Task Table

| Task ID | Description | Type | Parent Plan / Phase | Validation / Evidence | Owner | Status |
| --- | --- | --- | --- | --- | --- | --- |
| T-001 | Set `testpaths` to `TIL` and `tests` | test | PLN-001 | VAL-PLN-002: 2 of 2 sample tests collected | buenhyden | Done |
| T-002 | Limit path and quality checks to governance edits | doc | PLN-002 | VAL-PLN-001 | buenhyden | Done |
| T-003 | Add the human-owner exception to the `meta` scope | doc | PLN-003 | VAL-PLN-001 | buenhyden | Done |
| T-004 | Use the 40-line budget for `CLAUDE.md` | doc | PLN-004 | VAL-PLN-001: `CLAUDE.md` has 2 lines | buenhyden | Done |
| T-005 | Remove unused pydantic, structlog, and FastAPI settings | ops | PLN-005 | VAL-PLN-004 | buenhyden | Done |
| T-006 | Delete `rules/standards.md` | doc | PLN-006 | Only the March 2026 plan, a completed record, still names it | buenhyden | Done |
| T-007 | Add `git-workflow.md` to the gates in `bootstrap.md` | doc | PLN-007 | VAL-PLN-001 | buenhyden | Done |
| T-008 | Delete `cliff.toml` | ops | PLN-008 | No workflow, hook, or script refers to it | buenhyden | Done |
| T-009 | Correct the project description and the bug report example | ops | PLN-009 | VAL-PLN-003 | buenhyden | Done |
| T-010 | Pin GitHub Actions, turn off stored checkout credentials, and delete `.zizmor.yml` | ops | PLN-010 | VAL-PLN-005 | buenhyden | Done |
| T-011 | Correct the commit template and remove leftover ruff and ty settings and comments | ops | PLN-011 | VAL-PLN-003, VAL-PLN-006 | buenhyden | Done |
| T-012 | Correct six document templates | doc | PLN-012 | All runbook paths use `####-<topic>.md` | buenhyden | Done |
| T-013 | Correct the issue form links and the Dependabot settings | ops | PLN-013 | VAL-PLN-003; the last `pip` pull request was on 2026-04-12. After the merge, Dependabot opened its first `uv` pull requests, #67 to #71, on 2026-12-22 | buenhyden | Done |

## Verification Summary

- **VAL-PLN-001**: No stale paths, no Korean text in `docs/00.agent-governance/`, no broken links. `AGENTS.md` has 41 lines.
- **VAL-PLN-002**: `pytest --collect-only` on a scratch copy collected one test from `TIL/` and one from `tests/`.
- **VAL-PLN-003**: All commit-stage and pre-push hooks passed or had no files to check. `pip-audit` found no known vulnerabilities outside the ignore list in `.pre-commit-config.yaml`.
- **VAL-PLN-004**: Before the change, mypy failed with `No module named 'pydantic'`. After it, mypy and ruff pass.
- **VAL-PLN-005**: zizmor reported 6 findings before the change (5 high, 1 low), with or without `.zizmor.yml`. After it, zizmor reports none.
- **VAL-PLN-006**: The old `release:` example failed `cz check`. All 12 examples now pass.
