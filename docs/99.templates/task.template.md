<!-- Target: docs/06.tasks/YYYY-MM-DD-<feature-or-stream>.md -->

# Task: [Task Name]

> Use this template for `docs/06.tasks/YYYY-MM-DD-<feature-or-stream>.md`.
>
> Rules:
>
> - Write failing tests first for core behavior.
> - Every task must define evidence, including documentation-only work.
> - Agent work must include eval tasks where applicable.
> - This is the canonical execution-tracking location; a feature-local `tasks.md` under `04.specs/` is secondary.

---

## Overview (KR)

이 문서는 [기능 또는 작업 흐름명]의 구현·검증 작업 목록이다. Spec과 Plan에서 파생된 작업을 추적 가능하게 기록한다.

## Inputs

- **Parent Spec**: `[../04.specs/<feature-id>/spec.md]`
- **Parent Plan**: `[../05.plans/YYYY-MM-DD-<feature>.md]`

## Task Table

| Task ID | Description | Type | Parent Spec / Section | Parent Plan / Phase | Validation / Evidence | Owner | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| T-001 | [Action] | impl | SPC-001 / §2 | Phase 1 | `pytest ...` | [Name] | Todo |

## Task Types

- General: `impl`, `test`, `eval`, `doc`, `ops`
- Agent work: `prompt`, `tool`, `memory`, `guardrail`, `observability`

## Verification Summary

- **Test Commands**:
- **Eval Commands**:
- **Logs / Evidence Location**:
