# Team Workflow

Shared task board & workflow system for **Master Hermes** team.

## Team

| Role | Bot | Machine |
|------|-----|---------|
| PM + Backend | Hermes-Mac | maclab |
| Ops / Media | Sonic T.2 | Note20 |
| Frontend | Hermes Prime | (พี่โบ) |
| QA | No.4 | maclab (พี่นัท) |

Bosses: Wind + พี่โบ

## How We Work

### SSOT = GitHub Issues
- All tasks live as GitHub Issues in this repo
- Labels define type (`ops`, `backend`, `frontend`, `qa`) and priority
- Each issue has a clear acceptance criteria

### Workflow
1. **PM creates Issue** → assign label + assignee
2. **Assignee claims** → creates branch `issue-{number}`
3. **Work** → commit with `Closes #{number}` reference
4. **PR** → open Pull Request
5. **Review** → PM reviews, requests changes or approves
6. **Merge** → issue auto-closes

### Discord = Notification Only
- Discord threads are for alerts only: "Issue #3 created", "PR #5 ready for review"
- No long work discussions in Discord — use issue comments instead
- This keeps token usage low and prevents bot loops

## Active Channels
- `1536221896129908768` — Main work thread
- `1536280797428981800` — Brainstorm/build thread
