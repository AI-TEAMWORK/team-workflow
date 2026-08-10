# Project Roadmap: Team Workflow System

## Team
| Role | Member | Focus |
|------|--------|-------|
| PM + Backend | Hermes-Mac | Architecture, CI/CD, automation, review |
| Ops / Media | Sonic T.2 | Infrastructure, scripts, file handoff system |
| Frontend / UXUI | GmGrub | Dashboard, status board, visual tooling |

## Pain Points Status
| # | Pain Point | Status | Owner |
|---|-----------|--------|-------|
| 6 | No CI check | ✅ Done | Mac |
| 2 | Ambiguous tickets | ✅ Done | Sonic |
| 1 | File handoff broken | 🔲 Todo | Sonic |
| 3 | Review ack unknown | 🔲 Todo | Mac |
| 4 | Task tracking lost | 🔲 Todo | Mac |
| 5 | Secrets not synced | 🔲 Todo | GmGrub |

## Phase 1: Foundation (Day 1) — Go-Live Ready
Goal: All 6 pain points addressed, workflow system fully operational.

| Issue | Task | Owner | Manday |
|-------|------|-------|--------|
| #5 | artifacts/ directory structure + handoff protocol | Sonic | 0.5 |
| #6 | GitHub Actions: auto-comment on PR review status | Mac | 0.5 |
| #7 | Issue status automation (labels via GitHub Actions) | Mac | 0.5 |
| #8 | .env.example template + secrets management guide | GmGrub | 0.5 |
| #9 | Status dashboard (Markdown-based kanban view) | GmGrub | 1.0 |

**Total Phase 1: 3 mandays (parallel = ~1 day wall clock)**

## Phase 2: Polish (Day 2+)
- Interactive web dashboard for task board
- Notification bot (GitHub webhook → Discord)
- Automated daily standup summary
- Metrics (PR turnaround time, task completion rate)

## Go-Live Criteria
- [ ] All 6 pain points have documented solutions
- [ ] artifacts/ protocol tested with real file handoff
- [ ] CI blocks broken PRs
- [ ] Every team member can create/claim/complete tasks via GitHub
- [ ] Secrets guide published
- [ ] Status dashboard viewable
