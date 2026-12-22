# Path Validation Rules

Use this file to validate path integrity and prevent stale references in active governance docs.

## Validation Scope

- Root entrypoints: `AGENTS.md`, `CLAUDE.md`
- Governance docs: `docs/00.agent-governance/**/*.md`
- Docs index: `docs/README.md`
- Links only: every Markdown file in the repository

## Stale Patterns To Block

- Legacy non-numeric docs paths (short-form stage folders from old layouts).
- Invalid template path patterns like parent-directory template shortcuts.
- URI-style filesystem links.
- Removed files and layers: `GEMINI.md`, `.agent/`.

## Command

```bash
uv run pytest tests/test_docs.py
```

The pre-push hook and CI also run this test. When a rule in this file changes, update the test in the same change.

## Pass Criteria

- No stale path match outside this file.
- No Korean text in `docs/00.agent-governance/`.
- Root entrypoint files remain thin.
- No broken relative links in any Markdown file.
- `CLAUDE.md` imports resolve.
