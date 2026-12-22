# Unused Development Tools Plan

## Overview (KR)

이 문서는 저장소에서 쓰지 않는 개발 의존성과 설정 파일을 정리하는 실행 계획서다. 저장소 소유자가 2026-12-22에 레거시 정리를 요청했다.

## Context

The [Hook And README Refresh Plan](./2026-12-22-hook-and-readme-refresh-plan.md) left unused development dependencies and the opencode entries out of scope. This plan removes the dependencies that nothing in the repository uses, and the opencode entries, because the owner no longer uses opencode.

## Goals & In-Scope

- **Goals**: Keep only development tools that a hook, a setting, or a document uses, or that are run by hand.
- **In Scope**: The files listed in Work Breakdown.

## Non-Goals & Out-of-Scope

- **Out of Scope**: Test plugins, `pipdeptree`, and `zizmor`, which are run by hand or support future tests.

## Work Breakdown

| Task | Description | Files / Docs Affected | Validation Criteria |
| --- | --- | --- | --- |
| PLN-001 | Remove `nox` and `tox` (no configuration files), `nuitka` (nothing to compile), `setuptools` and `wheel` (the build backend is hatchling), and `httpx` (nothing imports it) | `pyproject.toml`, `uv.lock` | VAL-PLN-001, VAL-PLN-002 |
| PLN-002 | Remove the `py` override; no locked package depends on `py` | `pyproject.toml`, `uv.lock` | VAL-PLN-001 |
| PLN-003 | Delete `.env.example`; no code reads `APP_STAGE` | `.env.example` | No file refers to `APP_STAGE` |
| PLN-004 | Add the `chore` type to the pull request template | `.github/PULL_REQUEST_TEMPLATE.md` | VAL-PLN-001 |
| PLN-005 | Remove the opencode and `.sisyphus/` ignore entries | `.gitignore`, `.markdownlint-cli2.yaml` | Neither folder exists; VAL-PLN-001 |

## Verification Plan

| ID | Level | Description | Command / How to Run | Pass Criteria |
| --- | --- | --- | --- | --- |
| VAL-PLN-001 | Repository | All hooks on a scratch clone with a new environment | `pre-commit run --all-files` with `--hook-stage pre-commit` and `--hook-stage pre-push` | All hooks pass |
| VAL-PLN-002 | Config | Python and shell hooks on a scratch clone with sample files | The same commands | All hooks pass |

## Risks & Mitigations

| Risk | Impact | Mitigation |
| --- | --- | --- |
| A removed tool is needed later | Low | Add it again with `uv add --dev <name>` |

## Completion Criteria

- [x] Scoped work completed
- [x] Verification passed
- [x] Required docs updated

## Related Documents

- **Spec**: [Agent Governance Refactor Spec](../04.specs/00-agent-governance-refactor/spec.md) (completed record that defined the current governance structure)
- **Tasks**: [Unused Development Tools Tasks](../06.tasks/2026-12-22-unused-dev-tools.md)
