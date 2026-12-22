# Delivery Workflow Plan

## Overview (KR)

이 문서는 Git, 리뷰, QA, CI의 겹친 검사를 줄이고 빠진 검사를 채우는 실행 계획서다. 저장소 소유자가 2026-12-23에 승인했다.

## Context

The repository holds notebooks and Markdown, but its checks were set up for a Python product. Several tools checked the same thing, three hooks ran twice in CI, and the gitleaks hook checked nothing there. Links and commit messages had no automated gate.

## Goals & In-Scope

- **Goals**: One tool per purpose, one stage per hook, and a CI gate that matches the documented workflow.
- **In Scope**: The files listed in Work Breakdown.

## Non-Goals & Out-of-Scope

- **Non-goals**: A deployment or release process, a pull request size check, and automatic merging.
- **Out of Scope**: Test plugins kept for future tests, as the [Unused Development Tools Plan](./2026-12-22-unused-dev-tools-plan.md) decided. The owner later asked to apply the GitHub settings as well; see T-010 in the task record.

## Work Breakdown

| Task | Description | Files / Docs Affected | Validation Criteria |
| --- | --- | --- | --- |
| PLN-001 | Keep one tool per purpose and one stage per hook; add zizmor; move `pip-audit` to CI | `.pre-commit-config.yaml` | VAL-PLN-001, VAL-PLN-002 |
| PLN-002 | Remove the dependencies and settings of the removed tools, and the unused version bump settings | `pyproject.toml`, `uv.lock`, `.gitmessage` | VAL-PLN-001 |
| PLN-003 | Replace manual document checks with a test, and drop the default coverage gate, HTML report, and parallel run | `tests/test_docs.py`, `tests/README.md`, `pyproject.toml` | VAL-PLN-001, VAL-PLN-002 |
| PLN-004 | Check commit messages, cache hook environments, and stop checking merged results again | `.github/workflows/ci.yml` | VAL-PLN-001, VAL-PLN-003 |
| PLN-005 | Delete the greeting and stale workflows; skip the labeler for Dependabot; update hooks with Dependabot | `.github/workflows/`, `.github/dependabot.yml` | VAL-PLN-001 |
| PLN-006 | Limit the pull request checklist to what a person must judge | `.github/PULL_REQUEST_TEMPLATE.md` | VAL-PLN-001 |
| PLN-007 | Describe the workflow for people and agents | `CONTRIBUTING.md`, `README.md`, `.github/ABOUT.md`, `docs/00.agent-governance/rules/` | VAL-PLN-001 |
| PLN-008 | Remove the pytest plugins that only the old default options used | `pyproject.toml`, `uv.lock`, `.gitignore` | VAL-PLN-001 |

## Verification Plan

| ID | Level | Description | Command / How to Run | Pass Criteria |
| --- | --- | --- | --- | --- |
| VAL-PLN-001 | Repository | All hooks on a scratch clone | `pre-commit run --all-files` with `--hook-stage pre-commit` and `--hook-stage pre-push` | All hooks pass, and none runs in both stages |
| VAL-PLN-002 | Negative | Broken input on a scratch clone | Commit a broken link, a fake token, a type error, and an unsafe workflow, then run the hooks | Each one fails its check |
| VAL-PLN-003 | CI | The commands of `ci.yml` on a scratch clone | `cz check --rev-range` and `pre-commit run pip-audit --hook-stage manual --from-ref --to-ref` | An invalid message fails; `pip-audit` is skipped without a dependency change |

## Risks & Mitigations

| Risk | Impact | Mitigation |
| --- | --- | --- |
| A removed tool found something the kept tool does not | Low | The trade-offs are listed in the spec; add the tool again if it is needed |
| Without a ruleset, a direct push to `main` is not checked | Medium | Apply the GitHub settings in `CONTRIBUTING.md` right after the merge |

## Completion Criteria

- [x] Scoped work completed
- [x] Verification passed
- [x] Required docs updated

## Related Documents

- **Spec**: [Delivery Workflow Specification](../04.specs/01-delivery-workflow/spec.md)
- **Tasks**: [Delivery Workflow Tasks](../06.tasks/2026-12-23-delivery-workflow.md)
