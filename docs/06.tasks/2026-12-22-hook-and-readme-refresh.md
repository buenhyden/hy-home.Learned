# Task: Hook And README Refresh

## Overview (KR)

이 문서는 훅 최신화와 README 정리 작업의 실행 결과와 검증 증거를 기록한다.

## Inputs

- **Parent Spec**: [Agent Governance Refactor Spec](../04.specs/00-agent-governance-refactor/spec.md)
- **Parent Plan**: [Hook And README Refresh Plan](../05.plans/2026-12-22-hook-and-readme-refresh-plan.md)

## Task Table

| Task ID | Description | Type | Parent Plan / Phase | Validation / Evidence | Owner | Status |
| --- | --- | --- | --- | --- | --- | --- |
| T-001 | Update eight hooks and the hook Node.js version | ops | PLN-001 | VAL-PLN-002, VAL-PLN-003 | buenhyden | Done |
| T-002 | Remove ten `pip-audit` ignore entries | ops | PLN-002 | VAL-PLN-004 | buenhyden | Done |
| T-003 | Install all three hook types with one command, and document it | ops | PLN-003 | VAL-PLN-005 | buenhyden | Done |
| T-004 | Use the `pre-commit` stage name and remove commented-out blocks | ops | PLN-004 | VAL-PLN-002 | buenhyden | Done |
| T-005 | Rewrite three English overview READMEs in Korean | doc | PLN-005 | VAL-PLN-001 | buenhyden | Done |
| T-006 | Describe the notebook folder | doc | PLN-006 | VAL-PLN-001 | buenhyden | Done |
| T-007 | Add the governance notice to the ARD README | doc | PLN-007 | VAL-PLN-001 | buenhyden | Done |
| T-008 | Correct two statements in the Claude provider notes | doc | PLN-008 | VAL-PLN-001; checked against <https://code.claude.com/docs/en/memory> | buenhyden | Done |
| T-009 | Let tests import `TIL/` code, and ignore pytest report files | test | PLN-009 | VAL-PLN-003: before the change, pytest failed with `No module named 'TIL'` | buenhyden | Done |
| T-010 | Exclude notebooks from ty | test | PLN-010 | VAL-PLN-003: before the change, ty failed on imports in notebooks | buenhyden | Done |

## Verification Summary

- **VAL-PLN-001**: No stale paths, no Korean text in `docs/00.agent-governance/`, no broken links. `AGENTS.md` has 41 lines and `CLAUDE.md` has 2.
- **VAL-PLN-002**: All commit-stage and pre-push hooks passed or had no files to check.
- **VAL-PLN-003**: With a sample module, test, and shell script, both stages passed, including shellcheck, ty, mypy, bandit, docstr-coverage, and pytest. hadolint was not run because there is no Dockerfile. The commit-msg hook accepted a sample message.
- **VAL-PLN-004**: `pip-audit` found no known vulnerabilities without an ignore list.
- **VAL-PLN-005**: `pre-commit install` created the `pre-commit`, `commit-msg`, and `pre-push` hooks.
