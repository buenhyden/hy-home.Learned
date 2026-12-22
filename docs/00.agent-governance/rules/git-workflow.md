# Git Workflow Rules

## Core Rules

- Never revert unrelated user changes.
- Do not use destructive history-rewriting commands unless explicitly requested.
- Do not amend commits unless explicitly requested.
- Work on a branch and merge it into `main` through a pull request with a merge commit, not a squash or rebase. There is no `dev` branch.
- Write commit messages as Conventional Commits. The `commit-msg` hook checks them when hooks are installed, and CI checks every commit in a pull request.
- Merge only when the `quality-checks` CI job passes and the branch contains the latest `main`. CI does not check the result again after the merge.
- Merge, push to `main`, or delete branches only when the human owner asks.
- Validate the relevant checks after changes, including documentation-only changes when governance requires it.

## Documentation Changes

- If structure or responsibilities change, update the affected README files in the same workstream.
- Do not leave the repository in a state where root entrypoints and README navigation disagree.

## Review Readiness

- Keep changes scoped and explainable: one purpose per pull request.
- Leave formatting, lint, types, links, and commit messages to the automated checks. Review design, logic, security, and maintainability, as `CONTRIBUTING.md` describes.
- Preserve clear traceability to PRD, Spec, and Plan documents.
