# Task: Unused Development Tools

## Overview (KR)

이 문서는 쓰지 않는 개발 도구 정리 작업의 실행 결과와 검증 증거를 기록한다.

## Inputs

- **Parent Spec**: [Agent Governance Refactor Spec](../04.specs/00-agent-governance-refactor/spec.md)
- **Parent Plan**: [Unused Development Tools Plan](../05.plans/2026-12-22-unused-dev-tools-plan.md)

## Task Table

| Task ID | Description | Type | Parent Plan / Phase | Validation / Evidence | Owner | Status |
| --- | --- | --- | --- | --- | --- | --- |
| T-001 | Remove six development dependencies | ops | PLN-001 | VAL-PLN-001, VAL-PLN-002; `uv.lock` has 15 fewer packages | buenhyden | Done |
| T-002 | Remove the `py` override | ops | PLN-002 | VAL-PLN-001 | buenhyden | Done |
| T-003 | Delete `.env.example` | ops | PLN-003 | Nothing else referred to `APP_STAGE` | buenhyden | Done |
| T-004 | Add the `chore` type to the pull request template | doc | PLN-004 | VAL-PLN-001 | buenhyden | Done |
| T-005 | Remove the opencode and `.sisyphus/` ignore entries | ops | PLN-005 | VAL-PLN-001; neither folder exists | buenhyden | Done |

## Verification Summary

- **VAL-PLN-001**: All commit-stage and pre-push hooks passed or had no files to check, in an environment built from the new `uv.lock`.
- **VAL-PLN-002**: Both stages passed with a sample module, test, and shell script.
