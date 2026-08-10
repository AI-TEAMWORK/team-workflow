#!/usr/bin/env bash
# Deploy & Start Web Dashboard HTTP Server (Port 8085)
set -euo pipefail

REPO_DIR="/root/Code/github.com/MEYD-605/team-workflow"
DASHBOARD_DIR="$REPO_DIR/dashboard"
PORT=8085

echo "Starting Web Dashboard deployment..."
cd "$DASHBOARD_DIR"

if pgrep -f "python3 -m http.server $PORT" >/dev/null; then
    echo "Dashboard server is already running on port $PORT."
else
    nohup python3 -m http.server "$PORT" > /tmp/dashboard-server.log 2>&1 &
    sleep 2
    if pgrep -f "python3 -m http.server $PORT" >/dev/null; then
        echo "✓ Dashboard successfully deployed and running at http://0.0.0.0:$PORT"
    else
        echo "✗ Failed to start dashboard server."
        exit 1
    fi
fi
