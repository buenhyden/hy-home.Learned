# .github: GitHub 설정

GitHub 템플릿, Actions 워크플로, 자동 검사 설정을 모아 둔 폴더입니다.

- `workflows/ci.yml`: PR에서 전체 검사 실행. `main`에서는 훅 캐시를 만들 때만 실행
- `workflows/labeler.yml`: `labeler.yml`의 경로 규칙으로 PR에 라벨 추가 (Dependabot PR 제외)
- `ISSUE_TEMPLATE/`: 버그 신고와 기능 제안 양식
- `PULL_REQUEST_TEMPLATE.md`: PR 본문 양식
- `SECURITY.md`: 보안 취약점 신고 방법
- `CODEOWNERS`: PR 기본 검토자
- `dependabot.yml`: GitHub Actions, pre-commit 훅, Python 패키지의 주간 업데이트

리뷰 기준과 저장소 설정 방법은 [CONTRIBUTING.md](../CONTRIBUTING.md)에 있습니다.
