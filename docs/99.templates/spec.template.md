<!-- Target: docs/04.specs/<feature-id>/spec.md -->

# [Feature Name] Specification

> Use this template for `docs/04.specs/<feature-id>/spec.md`.
>
> Rules:
>
> - Every active spec must declare PRD and ARD references or make the absence explicit.
> - Verification is mandatory.
> - If this feature exposes an external API, link a dedicated API Spec.
> - Keep one `Overview (KR)` summary near the top.
> - This document is the parent design doc; API contracts live in `api-spec.md` and agent behavior in `agent-design.md` under the same feature directory.

---

## Overview (KR)

이 문서는 [기능명]의 기술 설계와 구현 계약을 정의하는 명세서다. PRD 요구를 기술적으로 구체화하고, 구현과 검증의 직접 기준이 된다.

## Strategic Boundaries & Non-goals

[What this spec owns, and what it does not.]

## Related Inputs

- **PRD**: `[../../01.prd/YYYY-MM-DD-<feature-or-system>.md]`
- **ARD**: `[../../02.ard/####-<system-or-domain>.md]`
- **Related ADRs**: `[../../03.adr/####-<short-title>.md]`

## Contracts

- **Config Contract**:
- **Data / Interface Contract**:
- **Governance Contract**:

## Core Design

- **Component Boundary**:
- **Key Dependencies**:
- **Tech Stack**:

## Data Modeling & Storage Strategy

- **Schema / Entity Strategy**:
- **Migration / Transition Plan**:

## Interfaces & Data Structures

### Core Interfaces

```python
from dataclasses import dataclass


@dataclass(frozen=True)
class ExampleContract:
    id: str
    name: str
```

## API Contract (If Applicable)

Contract-first 원칙: 이 기능이 외부 API를 제공하는 경우, 상세 API 계약은 별도 API Spec 문서에서 정의한다.

- **API Spec**: `[./api-spec.md]`
- **Policy**: API Spec은 `docs/api/` 같은 별도 최상위 경로가 아니라 현재 feature 디렉터리 아래에 둔다.
- **Machine-readable Contract**:
  - `./contracts/openapi.yaml`
  - `./contracts/service.proto`
  - `./contracts/schema.graphql`

## Agent Design (If Applicable)

Agent 역할, 도구, 프롬프트, 메모리, 가드레일, 평가는 별도 Agent Design 문서에서 정의한다.

- **Agent Design**: `[./agent-design.md]`

## Failure Modes, Fallback & Human Escalation

- **Failure Mode / Edge Case**:
- **Fallback**:
- **Human Escalation**:

## Verification

List each success criterion with the command, manual check, or evidence that proves it.

- **VAL-SPC-001**:
- **VAL-SPC-002**:

```bash
[command 1]
uv run pytest tests/test_[feature].py
```

## Related Documents

- **Plan**: `[../../05.plans/YYYY-MM-DD-<feature>.md]`
- **Tasks**: `[../../06.tasks/YYYY-MM-DD-<feature-or-stream>.md]`
- **Runbook**: `[../../09.runbooks/####-<topic>.md]`
