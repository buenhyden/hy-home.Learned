# 기여 가이드

브랜치, 커밋, 리뷰, 검사 방법을 모은 문서입니다. 에이전트가 따르는 규칙은 [git-workflow.md](./docs/00.agent-governance/rules/git-workflow.md)에 있습니다.

## 처음 한 번 설정

```bash
uv sync
uv run pre-commit install
git config commit.template .gitmessage
```

`pre-commit install`은 커밋, 커밋 메시지, push 단계 훅을 함께 설치합니다. 클론마다 한 번 실행해야 합니다. 마지막 줄은 커밋 메시지 안내를 띄우는 선택 설정입니다.

## 작업 흐름

1. 최신 `main`에서 작업 브랜치를 만듭니다. 이름은 `docs/<주제>`, `chore/<주제>`처럼 커밋 타입으로 시작합니다.
2. [Conventional Commits](https://www.conventionalcommits.org/) 형식으로 커밋합니다. 타입 목록은 `.gitmessage`에 있습니다.
3. `main`으로 PR을 열고 템플릿의 자가 리뷰를 마칩니다.
4. CI가 통과하고 브랜치가 최신 `main`을 포함하면 **병합 커밋**으로 병합합니다. squash와 rebase 병합은 쓰지 않습니다.
5. 병합된 브랜치를 삭제합니다.

`main`에 직접 push하지 않으며, `dev` 브랜치는 두지 않습니다. 배포와 버전 릴리즈도 없습니다.

## 단계별 검사

검사 목록은 `.pre-commit-config.yaml` 한 곳에서 관리하고, 로컬과 CI가 함께 씁니다.

| 단계 | 검사 | 범위 |
| --- | --- | --- |
| 커밋 | 파일 형식, markdownlint, Ruff, ty, 비밀정보, GitHub Actions 문법·보안, `uv.lock` | 변경 파일 |
| 커밋 메시지 | Conventional Commits 형식 | 해당 커밋 |
| push | pytest (문서 링크 검사 포함) | 저장소 전체 |
| PR | 위 검사 전체, PR의 커밋 메시지, 의존성이 바뀐 경우 `pip-audit` | 저장소 전체 |

- 로컬 훅은 빨리 알려 주는 용도이고, 병합 기준은 CI입니다. 훅은 설치하지 않거나 건너뛸 수 있기 때문입니다.
- 병합 뒤 `main`에서는 다시 검사하지 않습니다. 훅 설정, Python 버전, `ci.yml`이 바뀐 경우에만 캐시를 만들려고 CI를 실행합니다.
- `main`에 이미 있는 의존성의 새 취약점은 Dependabot 알림으로 확인합니다.

직접 실행할 때는 다음 명령을 씁니다.

```bash
uv run pre-commit run --all-files
uv run pytest
uv run pre-commit run pip-audit --hook-stage manual --all-files
```

테스트를 추가하는 방법은 [tests/README.md](./tests/README.md)를 참고합니다.

## 코드 리뷰

자동 검사가 맡는 형식과 스타일은 리뷰에서 다루지 않습니다. 사람은 다음을 봅니다.

- **설계와 범위**: 한 PR에 한 가지 목적만 있는지, 더 단순한 방법이 있는지
- **로직**: 설정과 코드가 의도대로 동작하는지
- **보안**: 비밀정보, 워크플로 권한, 새 의존성이 적절한지
- **유지보수성**: 나중에 읽어도 이유를 알 수 있는지, 중복이 없는지
- **문서**: 설명이 실제 저장소와 맞는지

한 번에 읽기 어려운 PR은 나눕니다. `uv.lock`처럼 자동으로 만들어진 변경은 크기를 따질 때 제외합니다.

현재 관리자가 한 명이고 자기 PR은 승인할 수 없으므로 필수 승인은 0명입니다. 작성자가 자가 리뷰를 합니다. 관리자가 늘면 1명으로 올립니다. 다른 사람과 Dependabot의 PR은 `CODEOWNERS`에 따라 관리자에게 리뷰가 요청됩니다.

## GitHub 저장소 설정

파일로 관리되지 않으므로 저장소 **Settings**에서 직접 맞춥니다.

**Rules > Rulesets**에서 `main` 대상 branch ruleset을 만들고 다음을 켭니다. 우회 대상(bypass)은 비워 둡니다.

- Restrict deletions
- Block force pushes
- Require a pull request before merging: 승인 0명, 허용할 병합 방식은 Merge만
- Require status checks to pass: `quality-checks`, Require branches to be up to date before merging

**General > Pull Requests**에서 다음과 같이 설정합니다.

- Allow merge commits만 켜고 squash와 rebase는 끕니다.
- Always suggest updating pull request branches를 켭니다.
- Automatically delete head branches를 켭니다.
