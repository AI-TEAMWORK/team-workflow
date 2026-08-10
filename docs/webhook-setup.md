# GitHub Webhook Setup Guide

This guide explains how to set up the `artifacts/scripts/github-discord-webhook.py` script to receive GitHub webhook events and forward notifications to Discord.

---

## 1. Prerequisites

- Python 3.8+
- Discord Webhook URL (from target Discord channel settings)

---

## 2. Configuration

Set the environment variables before starting the bridge:

```bash
export DISCORD_WEBHOOK_URL="https://discord.com/api/webhooks/your/webhook/url"
export WEBHOOK_PORT=8080
```

---

## 3. Running the Listener

Start the server using Python:

```bash
python3 artifacts/scripts/github-discord-webhook.py
```

---

## 4. GitHub Webhook Configuration

1. Go to your GitHub Repository → **Settings** → **Webhooks** → **Add webhook**.
2. **Payload URL**: `http://your-server-ip:8080/`
3. **Content type**: `application/json`
4. **Events**: Select **Issues** and **Pull requests**.
5. Save the webhook.

---

## 5. Event Format Output

- **Issue Created**: `📌 [Issue #N] Opened by username — Title`
- **PR Merged**: `🎉 [PR #N] Merged by username — Title`
- **PR Opened**: `🚀 [PR #N] Opened by username — Title`
