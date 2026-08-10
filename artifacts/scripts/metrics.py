#!/usr/bin/env python3
"""
Team Workflow Metrics — calculates PR turnaround, task completion, and velocity.
Run: python3 artifacts/scripts/metrics.py
Output: artifacts/configs/metrics-report.md
"""

import subprocess
import json
import os
from datetime import datetime, timezone

REPO = "AI-TEAMWORK/team-workflow"

def gh_json(cmd):
    """Run gh CLI command and return parsed JSON."""
    result = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
    if result.returncode != 0:
        print(f"Warning: {result.stderr.strip()}")
        return []
    try:
        return json.loads(result.stdout) if result.stdout.strip() else []
    except json.JSONDecodeError:
        return []

def get_issues(state="all"):
    """Fetch all issues."""
    return gh_json(["gh", "issue", "list", "--repo", REPO, "--state", state,
                     "--json", "number,title,state,createdAt,closedAt,labels,assignees", "--limit", "100"])

def get_prs(state="all"):
    """Fetch all PRs."""
    return gh_json(["gh", "pr", "list", "--repo", REPO, "--state", state,
                     "--json", "number,title,state,createdAt,mergedAt,closedAt", "--limit", "100"])

def parse_dt(dt_str):
    """Parse ISO datetime string."""
    if not dt_str:
        return None
    try:
        return datetime.fromisoformat(dt_str.replace("Z", "+00:00"))
    except (ValueError, AttributeError):
        return None

def hours_between(start, end):
    """Calculate hours between two datetimes."""
    if not start or not end:
        return None
    delta = end - start
    return round(delta.total_seconds() / 3600, 1)

def calc_pr_turnaround(prs):
    """Average time from PR creation to merge."""
    turnarounds = []
    for pr in prs:
        if pr.get("state") == "MERGED" or pr.get("mergedAt"):
            created = parse_dt(pr.get("createdAt"))
            merged = parse_dt(pr.get("mergedAt"))
            hrs = hours_between(created, merged)
            if hrs is not None:
                turnarounds.append(hrs)
    if not turnarounds:
        return None, 0
    avg = round(sum(turnarounds) / len(turnarounds), 1)
    return avg, len(turnarounds)

def calc_completion_rate(issues):
    """Percentage of closed issues."""
    total = len([i for i in issues if not i.get("labels") or True])  # all issues
    closed = len([i for i in issues if i.get("state") == "CLOSED"])
    if total == 0:
        return 0, 0, 0
    pct = round((closed / total) * 100, 1)
    return pct, closed, total

def calc_velocity(issues):
    """Issues closed per day."""
    closed_dates = []
    for i in issues:
        if i.get("state") == "CLOSED" and i.get("closedAt"):
            dt = parse_dt(i["closedAt"])
            if dt:
                closed_dates.append(dt.date())
    if not closed_dates:
        return 0
    date_range = (max(closed_dates) - min(closed_dates)).days + 1
    return round(len(closed_dates) / max(date_range, 1), 1)

def generate_report():
    """Generate metrics report."""
    issues = get_issues()
    prs = get_prs()
    
    avg_turnaround, pr_count = calc_pr_turnaround(prs)
    completion_pct, closed_count, total_count = calc_completion_rate(issues)
    velocity = calc_velocity(issues)
    
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    
    report = f"""# 📊 Team Workflow Metrics Report

Generated: {now}

---

## Pull Request Performance

| Metric | Value |
|--------|-------|
| Total PRs Merged | {pr_count} |
| Avg Turnaround | {f"{avg_turnaround} hours" if avg_turnaround else "N/A"} |

## Task Completion

| Metric | Value |
|--------|-------|
| Total Issues | {total_count} |
| Closed | {closed_count} |
| Open | {total_count - closed_count} |
| Completion Rate | {completion_pct}% |

## Velocity

| Metric | Value |
|--------|-------|
| Issues Closed Per Day | {velocity} |

---

## Issue Breakdown

| # | Title | State | Assignee |
|---|-------|-------|----------|
"""
    
    for issue in sorted(issues, key=lambda x: x.get("number", 0)):
        num = issue.get("number", "?")
        title = issue.get("title", "?")[:50]
        state = "✅" if issue.get("state") == "CLOSED" else "🔲"
        assignees = ", ".join(a.get("login", "?") for a in issue.get("assignees", []))
        report += f"| #{num} | {title} | {state} | {assignees} |\n"
    
    return report

if __name__ == "__main__":
    print("Calculating metrics...")
    report = generate_report()
    
    # Ensure directory exists
    os.makedirs("artifacts/configs", exist_ok=True)
    
    output_path = "artifacts/configs/metrics-report.md"
    with open(output_path, "w") as f:
        f.write(report)
    
    print(f"✅ Report saved to {output_path}")
    print("\n" + "="*50)
    print(report)
