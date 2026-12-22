# .github: GitHub 설정

GitHub 템플릿, Actions 워크플로, 자동 검사 설정을 모아 둔 폴더입니다.

- `workflows/ci.yml`: push와 PR에서 pre-commit 검사 실행
- `workflows/labeler.yml`: `labeler.yml`의 경로 규칙으로 PR에 라벨 추가
- `workflows/greetings.yml`: 첫 이슈와 첫 PR에 환영 댓글 작성
- `workflows/stale.yml`: 30일 동안 활동이 없는 이슈와 PR을 표시하고 7일 뒤 닫기
- `ISSUE_TEMPLATE/`: 버그 신고와 기능 제안 양식
- `PULL_REQUEST_TEMPLATE.md`: PR 본문 양식
- `SECURITY.md`: 보안 취약점 신고 방법
- `CODEOWNERS`: PR 기본 검토자
- `dependabot.yml`: GitHub Actions와 Python 패키지의 주간 업데이트
