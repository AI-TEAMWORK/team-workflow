# Artifacts Directory — Handoff Protocol

This directory is the **shared file repository** for cross-node collaboration (maclab ↔ Note20 ↔ other nodes).

---

## Naming Convention

All artifact files must follow this pattern:

```
artifacts/<type>/<issue-N>-<short-description>.<ext>
```

**Examples:**
- `artifacts/media/issue-5-storyboard-v1.png`
- `artifacts/scripts/issue-5-deploy-gateway.sh`
- `artifacts/configs/issue-5-ci-config.yml`

---

## Directory Structure

| Directory | Purpose |
|-----------|---------|
| `artifacts/media/` | Images, videos, generated media files |
| `artifacts/scripts/` | Shell scripts, Python utilities, automation tools |
| `artifacts/configs/` | Configuration files, YAML templates, env examples |

---

## Handoff Protocol

1. **Reference by Commit SHA:** When handing off a file, always reference the commit SHA: `artifacts/media/issue-5-storyboard-v1.png@7a36f6d`
2. **Git Pull Before Use:** Always `git pull origin main` before reading artifacts from another node.
3. **No Binary Secrets:** Never store API keys, tokens, or credentials in this directory. Use local `.env` files only.
4. **Maximum File Size:** Keep artifacts under 10MB. For larger files, use external storage and link here.
