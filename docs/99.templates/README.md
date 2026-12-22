# 99.templates

> [!NOTE]
> All AI agent interactions with this stage must comply with the [Agent Governance Hub](../00.agent-governance/README.md).

## 목적

이 폴더는 문서 템플릿을 저장한다. 새 문서는 이 폴더의 템플릿을 복사해 시작한다.

## 템플릿과 저장 위치

| 저장 위치 | 템플릿 |
| --- | --- |
| `01.prd/` | `prd.template.md` |
| `02.ard/` | `ard.template.md` |
| `03.adr/` | `adr.template.md` |
| `04.specs/<feature-id>/spec.md` | `spec.template.md` |
| `04.specs/<feature-id>/api-spec.md` | `api-spec.template.md` |
| `04.specs/<feature-id>/agent-design.md` | `agent-design.template.md` |
| `04.specs/<feature-id>/data-model.md` | `data-model.template.md` |
| `04.specs/<feature-id>/tests.md` | `tests.template.md` |
| `04.specs/<feature-id>/contracts/` | `openapi.template.yaml`, `service.template.proto`, `schema.template.graphql` |
| `05.plans/` | `plan.template.md` |
| `06.tasks/` | `task.template.md` |
| `07.guides/` | `guide.template.md` |
| `08.operations/` | `operation.template.md` |
| `09.runbooks/` | `runbook.template.md` |
| `10.incidents/` | `incident.template.md` |
| `11.postmortems/` | `postmortem.template.md` |
| `90.references/` | `reference.template.md` |
| 각 폴더의 `README.md` | `readme.template.md` |

`04.specs/` 하위 문서의 역할은 [04.specs README](../04.specs/README.md)에서 정의한다.

## 사용 원칙

1. 템플릿의 Target 경로를 실제 저장 위치와 맞춘다.
2. Target 주석, 사용 안내 블록, Placeholder는 모두 제거한다.
3. 해당하지 않는 `(If Applicable)` 섹션은 지운다.
4. 상대 경로만 사용하고, 문서 사이 참조는 실제 Markdown 링크로 쓴다.
5. PRD/ARD/ADR/Spec/Plan/Task의 추적성을 유지한다.
