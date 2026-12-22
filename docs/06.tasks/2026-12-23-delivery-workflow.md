# Task: Delivery Workflow

## Overview (KR)

이 문서는 Git, 리뷰, QA, CI 정리 작업의 실행 결과와 검증 증거를 기록한다.

## Inputs

- **Parent Spec**: [Delivery Workflow Specification](../04.specs/01-delivery-workflow/spec.md)
- **Parent Plan**: [Delivery Workflow Plan](../05.plans/2026-12-23-delivery-workflow-plan.md)

## Task Table

| Task ID | Description | Type | Parent Plan / Phase | Validation / Evidence | Owner | Status |
| --- | --- | --- | --- | --- | --- | --- |
| T-001 | Keep one tool per purpose and one stage per hook | ops | PLN-001 | VAL-PLN-001, VAL-PLN-002 | buenhyden | Done |
| T-002 | Run local hooks with the `uv` that pre-commit installs | ops | PLN-001 | Before the change, four hooks failed with `WinError 193` because `PATH` had a `uv` that Windows cannot run | buenhyden | Done |
| T-003 | Remove four development dependencies and unused settings | ops | PLN-002 | VAL-PLN-001; `uv sync` removed 12 packages | buenhyden | Done |
| T-004 | Add ty coverage for `tests/`, which mypy checked before | test | PLN-002 | VAL-PLN-001 | buenhyden | Done |
| T-005 | Add the document test and simplify the pytest settings | test | PLN-003 | VAL-PLN-002: 6 tests | buenhyden | Done |
| T-006 | Rework the CI workflow | ops | PLN-004 | VAL-PLN-001, VAL-PLN-003. Pull request #75 passed on GitHub. With the hook cache, the job took 21 seconds on #76, compared with 76 seconds before the change | buenhyden | Done |
| T-007 | Delete two workflows; update the labeler and Dependabot settings | ops | PLN-005 | VAL-PLN-001 | buenhyden | Done |
| T-008 | Rewrite the pull request template | doc | PLN-006 | VAL-PLN-001 | buenhyden | Done |
| T-009 | Add the contribution guide and update related documents | doc | PLN-007 | VAL-PLN-001 | buenhyden | Done |
| T-010 | Apply the `main` ruleset and the merge settings | ops | Risks & Mitigations | Read back through the GitHub API on 2026-12-23: active, no bypass, `quality-checks` required, merge commits only | buenhyden | Done |
| T-011 | Remove `pytest-html`, `pytest-metadata`, and `pytest-xdist`, which only the old default pytest options used | ops | PLN-008 | VAL-PLN-001 | buenhyden | Done |

## Verification Summary

- **VAL-PLN-001**: On a scratch clone, both stages passed on all files. The pre-push stage ran pytest only. `pre-commit install` created three hooks; the commit-msg hook rejected an invalid message, and a push ran pytest.
- **VAL-PLN-002**: A type error failed ty, a fake GitHub token failed detect-secrets, an unsafe workflow failed actionlint and zizmor, and a broken link failed pytest.
- **VAL-PLN-003**: `cz check` accepted the valid range and rejected an invalid commit. `pip-audit` was skipped without a dependency change, and found no known vulnerabilities in the new `uv.lock`.
- **Baseline**: Before the change, the CI gitleaks hook passed with a fake token committed, and one `.py` file without tests failed pytest because coverage was 0%.
