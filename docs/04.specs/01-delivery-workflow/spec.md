# Delivery Workflow Specification

## Overview (KR)

이 문서는 저장소의 Git, 리뷰, QA, CI가 서로 겹치지 않게 맞물리도록 하는 계약을 정의한다.

## Strategic Boundaries & Non-goals

This spec owns the branch and merge model, the review split, the stage of each check, and the CI triggers. It does not define a deployment or release process, because the repository publishes nothing.

## Related Inputs

- **PRD**: `N/A`. The repository owner requested and approved this work on 2026-12-23.
- **ARD**: `N/A`
- **Related ADRs**: `N/A`

## Contracts

- **Config Contract**: `.pre-commit-config.yaml` is the only list of checks. CI runs its stages instead of defining its own checks, except for the commit message range check.
- **Stage Contract**: Each hook runs in one stage. Each purpose has one tool.
- **Tool Contract**: Local hooks run the `uv` that pre-commit installs for them, so a different `uv` on `PATH` cannot break them.
- **Governance Contract**: `CONTRIBUTING.md` explains the workflow to people. `docs/00.agent-governance/rules/git-workflow.md` holds the rules for agents.

## Core Design

| Stage | Where | Checks | Role |
| --- | --- | --- | --- |
| Commit | `pre-commit`, `commit-msg` | Format, lint, types, secrets, workflows, lock file, commit message | Fast feedback on changed files |
| Push | `pre-push` | pytest, including `tests/test_docs.py` | Checks that need the whole repository |
| Pull request | `quality-checks` in `ci.yml` | Both stages on all files, commit messages, `pip-audit` when dependencies change | Merge gate |
| `main` | `ci.yml`, only when hook or CI settings change | Both stages on all files | Fills the shared hook cache |

Local hooks and CI run the same checks once each on purpose: hooks can be missing or skipped, so only CI can be the gate.

### Tool Decisions

| Purpose | Kept | Removed | Trade-off |
| --- | --- | --- | --- |
| Types | ty | mypy | No rule against untyped functions |
| Python security | ruff `S` | bandit | No notice for importing `subprocess` |
| Complexity | ruff `C90` | complexipy | Cyclomatic instead of cognitive complexity |
| Docstrings | ruff `D` | docstr-coverage | None |
| Secrets | detect-secrets | gitleaks | Fewer token rules; the gitleaks hook read staged changes only, so it checked nothing in CI |
| Workflows | actionlint, zizmor | check-github-workflows | None |

hadolint, shellcheck, and check-readthedocs are removed because no file matches them. Add shellcheck back with the first shell script.

## Failure Modes, Fallback & Human Escalation

- **New advisory for an existing dependency**: Dependabot alerts report it. It does not block unrelated pull requests.
- **Renamed CI job**: The required status check never reports. Change the GitHub ruleset together with the job name.
- **Human Escalation**: GitHub repository settings are changed only by the owner, or when the owner asks.

## Verification

- **VAL-SPC-001**: No hook runs in more than one stage.
- **VAL-SPC-002**: Both stages pass on all files.
- **VAL-SPC-003**: A broken link, a committed token, and an invalid commit message each fail a check.
- **VAL-SPC-004**: `pip-audit` is skipped when neither `pyproject.toml` nor `uv.lock` changes.

```bash
uv run pre-commit run --all-files --hook-stage pre-commit
uv run pre-commit run --all-files --hook-stage pre-push
```

## Related Documents

- **Plan**: [Delivery Workflow Plan](../../05.plans/2026-12-23-delivery-workflow-plan.md)
- **Tasks**: [Delivery Workflow Tasks](../../06.tasks/2026-12-23-delivery-workflow.md)
- **Runbook**: `N/A`
