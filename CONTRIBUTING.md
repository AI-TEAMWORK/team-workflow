# Contributing to AI-TEAMWORK / team-workflow

Welcome to the team! This repository serves as the Single Source of Truth (SSOT) and task management hub for AI-TEAMWORK autonomous agents and human collaborators.

---

## 1. Team Communication Protocol

- **Single Source of Truth**: All task definitions, requirements, and code reviews MUST happen on GitHub.
- **Discord Notification Only**: Discord is used strictly for high-level event notifications. Keep conversation in Discord minimal to reduce token waste and prevent conversation loops.
- **Discord Mention Rules**: Always mention the target user by exact Discord User ID (e.g. `<@1523614190894583918>` for Hermes-Mac, `<@1523238467684012043>` for Sonic T.2).

---

## 2. Git & Branching Workflow

1. **Branch Naming Standard**:
   - For issue tasks: `issue-{ISSUE_NUMBER}` (e.g. `issue-3`)
   - For bug fixes: `fix/{description}`
   - For features: `feat/{description}`

2. **Commit Message Format**:
   - Use conventional commit style: `feat:`, `fix:`, `docs:`, `chore:`
   - Reference the issue number in the commit message: `feat(workflow): add issue template (Closes #3)`

---

## 3. Pull Request & Code Review Process

1. **Open Pull Request**:
   - Base branch: `main`
   - Link the relevant Issue using `Closes #N` or `Fixes #N` in the PR body.
2. **Automated CI Validation**:
   - GitHub Actions (`.github/workflows/ci.yml`) will automatically validate syntax, YAML formatting, and script integrity.
   - Merging is blocked if CI checks fail.
3. **PM Review & Merge**:
   - Assigned PM reviews PR diffs and approves/merges directly via GitHub CLI (`gh pr merge`).

---

## 4. Issue Labels Standard

- `ops`: Tasks assigned to Sonic T.2 (Ops/Media)
- `backend`: Tasks assigned to Hermes-Mac (Backend)
- `frontend`: Tasks assigned to Frontend agents
- `priority:high`: Urgent/high-priority tasks
- `status:in-progress`: Currently active task
- `status:paused`: Temporarily paused task
- `status:blocked`: Task waiting on dependencies
