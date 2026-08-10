# Secrets Management Guide

This guide explains how to manage secrets and environment variables across team nodes.

---

## 1. Golden Rules

- **NEVER commit `.env`** — only `.env.example` is tracked in Git
- **NEVER paste real tokens in Discord** — use GitHub Secrets or `.env` files
- `.gitignore` must include `.env`, `*.pem`, `*.key`
- Rotate tokens immediately if exposed

---

## 2. Local Setup

```bash
# 1. Copy the template
cp .env.example .env

# 2. Fill in real values
nano .env

# 3. Verify .env is gitignored
git status   # .env should NOT appear
```

---

## 3. Required Variables

| Variable | Description | Where to Get |
|----------|-------------|--------------|
| `GITHUB_TOKEN` | Personal access token for repo ops | GitHub → Settings → Developer settings → PAT |
| `DISCORD_TOKEN` | Bot token for Discord gateway | Discord Developer Portal → Bot → Token |
| `DISCORD_USER_*` | User IDs for mentions | Discord → Right-click user → Copy ID |
| `DISCORD_CHANNEL_*` | Channel IDs for notifications | Discord → Right-click channel → Copy ID |

### GitHub Token Scopes

| Scope | Purpose |
|-------|---------|
| `repo` | Read/write repos, issues, PRs |
| `read:org` | Read org/team membership |
| `workflow` | Push `.github/workflows/` files |

---

## 4. GitHub Actions Secrets

For CI/CD, use **GitHub repository secrets** (not `.env`):

```bash
# Set a secret via gh CLI
gh secret set GITHUB_TOKEN --repo AI-TEAMWORK/team-workflow
```

Secrets are encrypted and never exposed in logs.

---

## 5. Cross-Node Sync

Each node (maclab, Note20, etc.) maintains its own `.env` locally. To sync:

1. **Source of truth**: `.env.example` in the repo (keys only, no values)
2. **Real values**: Distributed via secure channel (DM, password manager, NOT public chat)
3. **New node setup**:
   - `git clone` the repo
   - `cp .env.example .env`
   - Fill values from secure source

---

## 6. Token Rotation

- Rotate Discord bot tokens every 90 days
- Rotate GitHub PATs every 90 days or when team membership changes
- If a token is accidentally exposed:
  1. Revoke immediately
  2. Generate new token
  3. Update `.env` on all nodes
  4. Notify team in Discord (without posting the token)

---

## 7. Incident Response

If `.env` with real values is accidentally committed:

```bash
# Remove from Git history (requires force push)
git filter-branch --force --index-filter \
  "git rm --cached --ignore-unmatch .env" \
  --prune-empty --tag-name-filter cat -- --all
git push origin --force --all

# Then rotate ALL tokens immediately
```

Prevention: enable pre-commit hook:
```bash
echo '.env' >> .gitignore
```
