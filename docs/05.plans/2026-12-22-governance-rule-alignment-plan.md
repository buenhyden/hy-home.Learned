# Governance Rule Alignment Plan

## Overview (KR)

이 문서는 서로 충돌하던 거버넌스 규칙 3건과 pytest 수집 경로 1건을 맞추고, 쓰지 않는 도구 설정과 규칙 파일을 정리하는 실행 계획서다. 저장소 소유자가 2026-12-22에 모든 항목을 승인했다.

## Context

A prompt audit found rules that gave different answers to the same question, and a pytest setting that did not match the documented test location.

## Goals & In-Scope

- **Goals**: Leave one answer for each conflicting rule, and remove settings and files the project does not use.
- **In Scope**: The files listed in Work Breakdown.

## Non-Goals & Out-of-Scope

- **Non-goals**: New governance rules.
- **Out of Scope**: The opencode entries in `.gitignore` and `.markdownlint-cli2.yaml`.

## Work Breakdown

| Task | Description | Files / Docs Affected | Validation Criteria |
| --- | --- | --- | --- |
| PLN-001 | Collect tests under `TIL/` and drop the missing `libs/` and `services/` paths | `pyproject.toml`, `README.md` | pytest collects a test placed in `TIL/` |
| PLN-002 | Require path and quality checks before completion for governance edits only, as `AGENTS.md` does | `rules/bootstrap.md`, `rules/pre-task-checklist.md` | Both files agree with `AGENTS.md` |
| PLN-003 | Allow edits to `docs/01~99/` when a human owner explicitly requests them, as `documentation-protocol.md` does | `scopes/meta.md` | Both files state the same exception |
| PLN-004 | Use the 40-line budget for `CLAUDE.md` | `providers/claude.md` | Matches `quality-standards.md` |
| PLN-005 | Remove pydantic, structlog, and FastAPI settings; none of these packages is in `uv.lock` | `pyproject.toml` | mypy and ruff pass on a sample `.py` file |
| PLN-006 | Delete `standards.md`, which no active document links to and which repeats other rules | `rules/standards.md` | No active document refers to it |
| PLN-007 | Route agents to `git-workflow.md`, which no active document linked to | `rules/bootstrap.md` | `bootstrap.md` names the file |
| PLN-008 | Delete the unused git-cliff configuration; commitizen is set to update the changelog | `cliff.toml` | Nothing in the repository uses it |
| PLN-009 | Correct the placeholder project description and the bug report example | `pyproject.toml`, `.github/ISSUE_TEMPLATE/bug_report.yml` | VAL-PLN-003 |
| PLN-010 | Pin the GitHub Actions to commit hashes, stop checkout from storing credentials, and delete the zizmor ignore file, which had no effect | `.github/workflows/*.yml`, `.zizmor.yml` | VAL-PLN-005 |
| PLN-011 | Match the commit template to the types commitizen accepts and to this Python repository, and remove leftover settings and comments from another project | `.gitmessage`, `pyproject.toml` | VAL-PLN-003 and VAL-PLN-006 |
| PLN-012 | Correct template paths and replace examples from other projects | `agent-design`, `guide`, `readme`, `reference`, `runbook`, and `spec` templates in `docs/99.templates/` | Runbook paths match the runbook template, and reference links climb two levels |
| PLN-013 | Remove the link to Discussions, which is turned off, and a label that does not exist; switch Dependabot from `pip` to `uv` | `.github/ISSUE_TEMPLATE/config.yml`, `.github/dependabot.yml` | VAL-PLN-003, which validates the Dependabot file |

Rule, scope, and provider paths are under `docs/00.agent-governance/`.

## Verification Plan

| ID | Level | Description | Command / How to Run | Pass Criteria |
| --- | --- | --- | --- | --- |
| VAL-PLN-001 | Governance | Stale path, language, line budget, and link checks | Commands in `rules/path-validation.md` | Its pass criteria |
| VAL-PLN-002 | Config | Collection from `TIL/` and `tests/` | `pytest --collect-only` on a scratch copy with one sample test in each | Both tests are collected |
| VAL-PLN-003 | Repository | Commit and pre-push hooks | `pre-commit run --all-files` with `--hook-stage commit` and `--hook-stage pre-push` | All hooks pass |
| VAL-PLN-004 | Config | Type check and lint | `mypy --strict .` and `ruff check .` on a scratch copy with one sample file | Both pass |
| VAL-PLN-005 | Security | Workflow scan without an ignore file | `zizmor --offline .github/workflows` | No findings reported |
| VAL-PLN-006 | Config | Every example in the commit template is a valid message | `cz check --message` on each `ex)` line | All examples pass |

## Risks & Mitigations

| Risk | Impact | Mitigation |
| --- | --- | --- |
| Non-governance work no longer has to run the path checks | Low | Checks required by the touched files still apply, and CI runs pre-commit on all files |
| Pinned actions do not pick up new releases by themselves | Low | Dependabot opens weekly update pull requests for GitHub Actions |
| Dependabot opens more Python update pull requests after the switch to `uv` | Low | Minor and patch updates are grouped, with a 7-day cooldown and a limit of 10 open pull requests |

## Completion Criteria

- [x] Scoped work completed
- [x] Verification passed
- [x] Required docs updated

## Related Documents

- **Spec**: [Agent Governance Refactor Spec](../04.specs/00-agent-governance-refactor/spec.md) (completed record that defined the current governance structure)
- **Tasks**: [Governance Rule Alignment Tasks](../06.tasks/2026-12-22-governance-rule-alignment.md)
