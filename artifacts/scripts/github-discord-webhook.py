#!/usr/bin/env python3
"""
GitHub Webhook to Discord Notification Bridge
Listens for GitHub webhook events (PRs, Issues) and posts formatted alerts to Discord.
"""
import os
import json
import urllib.request
import urllib.parse
from http.server import HTTPServer, BaseHTTPRequestHandler

DISCORD_WEBHOOK_URL = os.getenv("DISCORD_WEBHOOK_URL", "")
PORT = int(os.getenv("WEBHOOK_PORT", "8080"))

def send_discord_notification(content: str):
    if not DISCORD_WEBHOOK_URL:
        print("[Warning] DISCORD_WEBHOOK_URL not set. Skipping notification.")
        print(f"[Payload]: {content}")
        return False
    
    payload = json.dumps({"content": content}).encode("utf-8")
    req = urllib.request.Request(
        DISCORD_WEBHOOK_URL,
        data=payload,
        headers={"Content-Type": "application/json", "User-Agent": "GitHub-Discord-Bridge"}
    )
    try:
        with urllib.request.urlopen(req) as resp:
            return resp.status == 204 or resp.status == 200
    except Exception as e:
        print(f"[Error] Failed to send Discord notification: {e}")
        return False

class WebhookHandler(BaseHTTPRequestHandler):
    def do_POST(self):
        content_length = int(self.headers.get('Content-Length', 0))
        event_type = self.headers.get('X-GitHub-Event', 'unknown')
        body = self.rfile.read(content_length)
        
        try:
            data = json.loads(body.decode('utf-8'))
            msg = self.format_message(event_type, data)
            if msg:
                send_discord_notification(msg)
                self.send_response(200)
                self.end_headers()
                self.wfile.write(b"OK")
            else:
                self.send_response(200)
                self.end_headers()
                self.wfile.write(b"Event ignored")
        except Exception as e:
            self.send_response(400)
            self.end_headers()
            self.wfile.write(f"Error: {e}".encode('utf-8'))

    def format_message(self, event_type: str, data: dict) -> str:
        if event_type == "issues":
            action = data.get("action")
            issue = data.get("issue", {})
            title = issue.get("title")
            num = issue.get("number")
            user = issue.get("user", {}).get("login")
            if action in ["opened", "closed", "reopened"]:
                return f"📌 **[Issue #{num}]** {action.capitalize()} by `{user}` — *{title}*"
        
        elif event_type == "pull_request":
            action = data.get("action")
            pr = data.get("pull_request", {})
            title = pr.get("title")
            num = pr.get("number")
            user = pr.get("user", {}).get("login")
            merged = pr.get("merged", False)
            
            if action == "closed" and merged:
                return f"🎉 **[PR #{num}]** Merged by `{user}` — *{title}*"
            elif action in ["opened", "reopened"]:
                return f"🚀 **[PR #{num}]** Opened by `{user}` — *{title}*"

        return ""

def run_server():
    server = HTTPServer(('0.0.0.0', PORT), WebhookHandler)
    print(f"Webhook listener running on port {PORT}...")
    server.serve_forever()

if __name__ == "__main__":
    run_server()
