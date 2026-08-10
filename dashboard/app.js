const REPO = 'AI-TEAMWORK/team-workflow';
const API_URL = `https://api.github.com/repos/${REPO}/issues?state=all&per_page=100`;

async function fetchIssues() {
  try {
    const response = await fetch(API_URL);
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    
    // Exclude Pull Requests from Issues API
    const issues = data.filter(item => !item.pull_request);
    renderKanban(issues);
    
    document.getElementById('last-updated').textContent = `Last updated: ${new Date().toLocaleTimeString()}`;
  } catch (err) {
    console.error('Failed to fetch issues:', err);
    document.getElementById('last-updated').textContent = 'Error loading data';
  }
}

function renderKanban(issues) {
  const lists = {
    backlog: document.getElementById('list-backlog'),
    inProgress: document.getElementById('list-in-progress'),
    review: document.getElementById('list-review'),
    done: document.getElementById('list-done')
  };

  const counts = { backlog: 0, inProgress: 0, review: 0, done: 0 };

  // Clear existing cards
  Object.values(lists).forEach(el => el.innerHTML = '');

  issues.forEach(issue => {
    const card = createCardElement(issue);
    const labels = issue.labels.map(l => l.name);

    if (issue.state === 'closed') {
      lists.done.appendChild(card);
      counts.done++;
    } else if (labels.includes('status:in-progress')) {
      lists.inProgress.appendChild(card);
      counts.inProgress++;
    } else if (labels.includes('status:blocked') || labels.includes('status:paused')) {
      lists.review.appendChild(card);
      counts.review++;
    } else {
      lists.backlog.appendChild(card);
      counts.backlog++;
    }
  });

  document.getElementById('count-backlog').textContent = counts.backlog;
  document.getElementById('count-in-progress').textContent = counts.inProgress;
  document.getElementById('count-review').textContent = counts.review;
  document.getElementById('count-done').textContent = counts.done;
}

function createCardElement(issue) {
  const card = document.createElement('div');
  card.className = 'card';

  const assignee = issue.assignees && issue.assignees.length > 0
    ? `@${issue.assignees[0].login}`
    : 'Unassigned';

  const labelsHtml = issue.labels
    .map(l => `<span class="label-tag">${l.name}</span>`)
    .join('');

  card.innerHTML = `
    <span class="card-num">#${issue.number}</span>
    <div class="card-title">${escapeHtml(issue.title)}</div>
    <div class="card-meta">
      <span class="card-assignee">👤 ${assignee}</span>
      <div class="card-labels">${labelsHtml}</div>
    </div>
  `;

  return card;
}

function escapeHtml(text) {
  const div = document.createElement('div');
  div.textContent = text;
  return div.innerHTML;
}

document.getElementById('refresh-btn').addEventListener('click', fetchIssues);

// Initial fetch and 60s timer
fetchIssues();
setInterval(fetchIssues, 60000);
