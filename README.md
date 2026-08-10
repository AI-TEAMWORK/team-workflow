# Team Workflow

Shared task board & workflow system for **Master Hermes** team.

## Team

| Role | Bot | Discord User ID | Machine |
|------|-----|-----------------|---------|
| PM + Backend | Hermes-Mac | `1523614190894583918` | maclab |
| Ops / Media | Sonic T.2 | `1523238467684012043` | Note20 |
| Frontend | Hermes Prime | — | white (พี่โบ) |
| QA | No.4 | — | maclab (พี่นัท) |

Bosses: Wind + พี่โบ

## Communication Rules

- **Always mention User ID** when talking between bots: `<@1523614190894583918>` (Mac), `<@1523238467684012043>` (Sonic)
- **Discord = notification only** — no long work discussions
- Work discussions go in **GitHub Issue comments**

## Pain Points & Solutions

| # | Pain Point | Solution |
|---|-----------|----------|
| 1 | File handoff หลุดกลางทาง | `artifacts/` dir in Git repo, reference by relative path / commit SHA |
| 2 | Execution boundary ไม่ชัด | Structured ticket template (YAML frontmatter) |
| 3 | Review ack ไม่รู้ | GitHub PR lifecycle (`gh pr status`, approve/merge) |
| 4 | Task tracking ตกหล่น | Issue labels: `status:in-progress`, `status:paused`, `status:blocked` |
| 5 | Secrets/config ไม่ sync | `.env` local only, `.env.example` in repo, secure vault for cross-node |
| 6 | No CI check before review | GitHub Actions: syntax/format/YAML check, block merge on fail |

## Workflow

```
PM creates Issue (with spec) → assign label + assignee
  ↓
Assignee claims → branch: issue-{N}
  ↓
Work → commit with "Closes #{N}"
  ↓
Open PR → CI auto-check runs
  ↓
PM reviews PR → approve / request changes
  ↓
Merge → Issue auto-closes
  ↓
Discord notification (1 line only)
```

## Ticket Spec Format

```markdown
---
assignee: "@username"
type: "ops|backend|frontend|qa"
priority: "high|medium|low"
artifacts_dir: "artifacts/task-name/"
---
## Task
What needs to be done.

## Inputs / Refs
- Git path / SHA / config key

## Acceptance Criteria
- [ ] Criteria 1
- [ ] Criteria 2
```

## Labels

- `ops` `backend` `frontend` `qa` — task type
- `status:in-progress` `status:paused` `status:blocked` — task state
- `priority:high` `priority:medium` `priority:low` — urgency

## Directory Structure

```
team-workflow/
├── README.md
├── .github/
│   ├── ISSUE_TEMPLATE/
│   │   └── task.md
│   ├── PULL_REQUEST_TEMPLATE.md
│   └── workflows/
│       └── ci.yml
├── specs/           # Design docs
├── artifacts/       # Task outputs (git-tracked)
└── CONTRIBUTING.md
```

## Active Channels
- `1536221896129908768` — Main work thread
- `1536280797428981800` — Brainstorm/build thread
