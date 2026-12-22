# Hook And README Refresh Plan

## Overview (KR)

이 문서는 pre-commit 훅을 최신화하고, 언어 정책과 맞지 않거나 내용이 낡은 README를 고치는 실행 계획서다. 저장소 소유자가 2026-12-22에 요청했다.

## Context

A second prompt audit, run after the [Governance Rule Alignment Plan](./2026-12-22-governance-rule-alignment-plan.md) was merged, found outdated hooks, ignore entries for packages the project does not use, a pytest setup that could not import `TIL/` code, and overview READMEs that did not follow the Korean language policy.

## Goals & In-Scope

- **Goals**: Hooks run at their latest releases, and overview READMEs match the repository and the language policy.
- **In Scope**: The files listed in Work Breakdown.

## Non-Goals & Out-of-Scope

- **Non-goals**: New governance rules or new hooks.
- **Out of Scope**: The opencode entries in `.gitignore`, unused development dependencies, and settings outside this repository.

## Work Breakdown

| Task | Description | Files / Docs Affected | Validation Criteria |
| --- | --- | --- | --- |
| PLN-001 | Update eight hooks and the hook Node.js version | `.pre-commit-config.yaml` | VAL-PLN-002, VAL-PLN-003 |
| PLN-002 | Remove ten `pip-audit` ignore entries; none of the affected packages is in `uv.lock` | `.pre-commit-config.yaml` | VAL-PLN-004 |
| PLN-003 | Install the commit, commit-msg, and pre-push hooks with one command, and document it | `.pre-commit-config.yaml`, `README.md` | VAL-PLN-005 |
| PLN-004 | Replace the old `commit` stage name with `pre-commit`, and remove commented-out blocks | `.github/workflows/ci.yml`, `.github/dependabot.yml`, `.pre-commit-config.yaml`, `README.md` | VAL-PLN-002 |
| PLN-005 | Rewrite the English overview READMEs in Korean, and drop purposes the repository does not have | `scripts/README.md`, `tests/README.md`, `.github/ABOUT.md` | VAL-PLN-001 |
| PLN-006 | Describe the notebook folder, whose README had only a title | `TIL/README.md` | VAL-PLN-001 |
| PLN-007 | Add the governance notice that the other stage READMEs have | `docs/02.ard/README.md` | VAL-PLN-001 |
| PLN-008 | Match two statements to the current Claude Code memory documentation | `docs/00.agent-governance/providers/claude.md` | VAL-PLN-001 |
| PLN-009 | Let tests in `tests/` import code from `TIL/`, and ignore the report files pytest writes | `pyproject.toml`, `.gitignore` | VAL-PLN-003 |
| PLN-010 | Exclude notebooks from ty; they import packages this project does not install, so the first `.py` file would have failed the hook | `pyproject.toml` | VAL-PLN-003 |

## Verification Plan

| ID | Level | Description | Command / How to Run | Pass Criteria |
| --- | --- | --- | --- | --- |
| VAL-PLN-001 | Governance | Stale path, language, line budget, and link checks | Commands in `docs/00.agent-governance/rules/path-validation.md` | Its pass criteria |
| VAL-PLN-002 | Repository | All hooks on a scratch clone with these changes | `pre-commit run --all-files` with `--hook-stage pre-commit` and `--hook-stage pre-push` | All hooks pass |
| VAL-PLN-003 | Config | Python and shell hooks, which have no files to check in this repository | The same commands on a scratch clone with sample files | The updated hooks run and pass |
| VAL-PLN-004 | Security | Dependency scan without an ignore list | `pip-audit --desc --strict` | No known vulnerabilities |
| VAL-PLN-005 | Config | Hook installation | `pre-commit install` in a scratch clone | Three hook files are created |

## Risks & Mitigations

| Risk | Impact | Mitigation |
| --- | --- | --- |
| A new advisory fails CI now that the ignore list is empty | Low | Update the package, or add an entry with its reason |

## Completion Criteria

- [x] Scoped work completed
- [x] Verification passed
- [x] Required docs updated

## Related Documents

- **Spec**: [Agent Governance Refactor Spec](../04.specs/00-agent-governance-refactor/spec.md) (completed record that defined the current governance structure)
- **Tasks**: [Hook And README Refresh Tasks](../06.tasks/2026-12-22-hook-and-readme-refresh.md)
