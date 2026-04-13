document.addEventListener('DOMContentLoaded', () => {
    // DOM Elements
    const statusBadge = document.getElementById('system-status');
    const statusText = statusBadge.querySelector('span:not(.status-dot)');
    const openCountBadge = document.getElementById('open-count');
    const issuesContainer = document.getElementById('issues-container');
    const filterStatus = document.getElementById('filter-status');
    const refreshBtn = document.getElementById('refresh-btn');
    const newIssueForm = document.getElementById('new-issue-form');
    const formMessage = document.getElementById('form-message');
    const issueTemplate = document.getElementById('issue-template');

    // State
    const API_BASE = window.location.origin;

    // Initialization
    checkSystemStatus();
    fetchIssues();

    // Event Listeners
    refreshBtn.addEventListener('click', () => {
        const icon = refreshBtn.querySelector('svg');
        icon.style.transform = `rotate(${parseInt(icon.dataset.rot || 0) + 180}deg)`;
        icon.dataset.rot = parseInt(icon.dataset.rot || 0) + 180;
        fetchIssues();
    });

    filterStatus.addEventListener('change', fetchIssues);

    newIssueForm.addEventListener('submit', async (e) => {
        e.preventDefault();
        
        const btn = newIssueForm.querySelector('button[type="submit"]');
        const originalText = btn.innerHTML;
        btn.innerHTML = `<div class="spinner" style="width: 18px; height: 18px; margin: 0; border-width: 2px;"></div>`;
        btn.disabled = true;

        const payload = {
            title: document.getElementById('title').value,
            description: document.getElementById('description').value,
            label: document.getElementById('label').value,
            priority: document.getElementById('priority').value
        };

        try {
            const response = await fetch(`${API_BASE}/issues`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(payload)
            });

            if (response.ok) {
                showMessage('Issue created successfully!', 'success');
                newIssueForm.reset();
                fetchIssues(); // Refresh list
            } else {
                const data = await response.json();
                showMessage(`Error: ${data.error || 'Failed to create issue'}`, 'error');
            }
        } catch (error) {
            showMessage('Network error occurred.', 'error');
        } finally {
            btn.innerHTML = originalText;
            btn.disabled = false;
        }
    });

    // API Functions
    async function checkSystemStatus() {
        try {
            const response = await fetch(`${API_BASE}/`);
            if (response.ok) {
                const data = await response.json();
                statusBadge.classList.remove('offline');
                statusBadge.classList.add('online');
                statusText.textContent = `v${data.version} Online`;
            } else {
                setOffline();
            }
        } catch (error) {
            setOffline();
        }
    }

    function setOffline() {
        statusBadge.classList.remove('online');
        statusBadge.classList.add('offline');
        statusText.textContent = 'API Offline';
    }

    async function fetchIssues() {
        issuesContainer.innerHTML = `
            <div class="empty-state">
                <div class="spinner"></div>
                <p>Loading issues...</p>
            </div>
        `;

        const filter = filterStatus.value;
        const query = filter ? `?status=${filter}` : '';

        try {
            const response = await fetch(`${API_BASE}/issues${query}`);
            if (response.ok) {
                const data = await response.json();
                renderIssues(data.issues, filter);
            } else {
                issuesContainer.innerHTML = '<div class="empty-state">Failed to load issues.</div>';
            }
        } catch (error) {
            issuesContainer.innerHTML = '<div class="empty-state">Network error while loading issues.</div>';
        }
        
        // Always refresh system status quietly
        checkSystemStatus();
    }

    function renderIssues(issues, appliedFilter) {
        issuesContainer.innerHTML = '';

        if (issues.length === 0) {
            issuesContainer.innerHTML = `
                <div class="empty-state" style="opacity: 0; animation: slideIn 0.3s ease-out forwards;">
                    <svg viewBox="0 0 24 24" width="48" height="48" stroke="var(--text-secondary)" stroke-width="1" fill="none" class="mb-3"><circle cx="12" cy="12" r="10"></circle><line x1="12" y1="8" x2="12" y2="12"></line><line x1="12" y1="16" x2="12.01" y2="16"></line></svg>
                    <p>No ${appliedFilter ? appliedFilter + ' ' : ''}issues found.</p>
                </div>
            `;
            updateOpenCount(0);
            return;
        }

        // Sort: open first, then newest first
        issues.sort((a, b) => {
            if (a.status !== b.status) return a.status === 'open' ? -1 : 1;
            return b.id - a.id; // Descending ID
        });

        let openCount = 0;

        issues.forEach((issue, index) => {
            if (issue.status === 'open') openCount++;

            const clone = issueTemplate.content.cloneNode(true);
            const card = clone.querySelector('.issue-card');
            
            // Stagger animation
            card.style.animationDelay = `${index * 0.05}s`;
            
            if (issue.status === 'closed') {
                card.classList.add('closed');
            }

            clone.querySelector('.issue-id').textContent = `#${issue.id}`;
            clone.querySelector('.issue-title').textContent = issue.title;
            clone.querySelector('.issue-desc').textContent = issue.description || 'No description provided.';
            
            // Tags
            clone.querySelector('.tag-label').textContent = issue.label;
            
            const prioTag = clone.querySelector('.tag-priority');
            prioTag.textContent = issue.priority;
            prioTag.classList.add(issue.priority);

            const statusTag = clone.querySelector('.tag-status');
            statusTag.textContent = issue.status;
            statusTag.classList.add(issue.status);

            // Date formatting
            const dateStr = issue.created_at;
            const date = new Date(dateStr);
            clone.querySelector('.issue-date').textContent = `Opened ${date.toLocaleDateString()} ${date.toLocaleTimeString([], {hour: '2-digit', minute:'2-digit'})}`;

            // Close button action
            const closeBtn = clone.querySelector('.btn-close-issue');
            closeBtn.addEventListener('click', () => closeIssue(issue.id, card));

            issuesContainer.appendChild(clone);
        });

        updateOpenCount(openCount);
    }

    async function closeIssue(id, cardElement) {
        if (!confirm(`Are you sure you want to close issue #${id}?`)) return;

        // Optimistic UI update
        const closeBtnInner = cardElement.querySelector('.btn-close-issue').innerHTML;
        cardElement.querySelector('.btn-close-issue').innerHTML = `<div class="spinner" style="width:14px;height:14px;margin:0;border-width:2px;border-top-color:white;"></div>`;

        try {
            const response = await fetch(`${API_BASE}/issues/${id}`, {
                method: 'PUT'
            });

            if (response.ok) {
                // Success - trigger re-fetch to organize list properly
                fetchIssues();
            } else {
                alert('Failed to close issue.');
                cardElement.querySelector('.btn-close-issue').innerHTML = closeBtnInner;
            }
        } catch (error) {
            alert('Network error while closing issue.');
            cardElement.querySelector('.btn-close-issue').innerHTML = closeBtnInner;
        }
    }

    function updateOpenCount(count) {
        // If filtering by 'closed', open count wouldn't be accurate for the total system,
        // but we'll show it based on what's visible, or if we want global, we could use the / check.
        // For simplicity, we just use the visible open count from the fetch.
        if (filterStatus.value === 'closed') {
            openCountBadge.textContent = '0';
        } else {
            openCountBadge.textContent = count;
        }
    }

    function showMessage(msg, type) {
        formMessage.textContent = msg;
        formMessage.className = `form-message ${type}`;
        
        // Clear message after 3 seconds
        setTimeout(() => {
            formMessage.textContent = '';
            formMessage.className = 'form-message';
        }, 3000);
    }
});
