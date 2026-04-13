"""
Bug Tracking and Change Management System
==========================================
A Python Flask REST API for tracking bugs and managing software changes,
demonstrating Software Configuration Management (SCM) practices
with automated deployment using Ansible.

This application uses an in-memory Python dictionary for storage,
making it easy to run without any database dependencies.

Author  : Student Project
Version : 1.0.0
"""

import os
import requests
from flask import Flask, request, jsonify, render_template
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

# ---------------------------------------------------------------------------
# Application Setup
# ---------------------------------------------------------------------------
app = Flask(__name__)

# ---------------------------------------------------------------------------
# In-Memory Data Store
# ---------------------------------------------------------------------------
# A plain Python dict is used as the data store. Each key is an integer ID,
# and each value is a dict representing an issue. This avoids the need for
# any external database and keeps the project focused on SCM concepts.
issues_store: dict[int, dict] = {}
next_id: int = 1  # Auto-increment counter for issue IDs


# ---------------------------------------------------------------------------
# Route: GET / — System Status
# ---------------------------------------------------------------------------
# Returns the system name, current version, and running status as JSON.
# This is useful for health checks and quick verification that the
# application is up and running after deployment.
@app.route("/")
def system_status():
    """Return system name, version, and running status."""
    return jsonify({
        "system": "Bug Tracking & Change Management System",
        "version": "1.0.0",
        "status": "running",
        "total_issues": len(issues_store),
        "open_issues": sum(1 for i in issues_store.values() if i["status"] == "open"),
        "closed_issues": sum(1 for i in issues_store.values() if i["status"] == "closed"),
    })


# ---------------------------------------------------------------------------
# Route: POST /issues — Create a New Issue
# ---------------------------------------------------------------------------
# Accepts a JSON body with the fields: title (required), description,
# label, and priority. Assigns an auto-incremented ID and sets the
# initial status to "open". Returns 201 Created on success.
@app.route("/issues", methods=["POST"])
def create_issue():
    """Create a new issue from a JSON request body."""
    global next_id

    data = request.get_json(force=True)

    # Validate that the required 'title' field is present
    if not data or not data.get("title"):
        return jsonify({"error": "Title is required"}), 400

    # Build the issue dictionary with an auto-incremented ID
    issue = {
        "id": next_id,
        "title": data["title"],
        "description": data.get("description", ""),
        "label": data.get("label", "bug"),
        "priority": data.get("priority", "medium"),
        "status": "open",
        "created_at": datetime.now().isoformat(),
        "closed_at": None,
    }

    # -- GitHub Sync: Create Issue on GitHub --
    github_token = os.environ.get("GITHUB_TOKEN")
    github_repo = os.environ.get("GITHUB_REPO")
    
    if github_token and github_repo and github_token != "your_token_here":
        url = f"https://api.github.com/repos/{github_repo}/issues"
        headers = {
            "Authorization": f"token {github_token}",
            "Accept": "application/vnd.github.v3+json"
        }
        payload = {
            "title": issue["title"],
            "body": issue["description"],
            "labels": [issue["label"], f"priority:{issue['priority']}"]
        }
        try:
            resp = requests.post(url, json=payload, headers=headers)
            if resp.status_code == 201:
                github_data = resp.json()
                # Override the local ID with the GitHub issue number
                issue["id"] = github_data["number"]
                issue["github_url"] = github_data.get("html_url")
            else:
                print(f"Failed to create GitHub issue: {resp.status_code} {resp.text}")
        except Exception as e:
            print(f"Error communicating with GitHub: {e}")

    # Store the issue using its final calculated ID
    issues_store[issue["id"]] = issue
    
    # If the local auto-incrementing ID was used, increment the counter
    if issue["id"] == next_id:
        next_id += 1

    return jsonify({"message": "Issue created successfully", "issue": issue}), 201


# ---------------------------------------------------------------------------
# Route: GET /issues — List All Issues
# ---------------------------------------------------------------------------
# Returns a JSON array of all issues currently stored. Supports optional
# query-string filters for status and label (e.g., /issues?status=open).
@app.route("/issues", methods=["GET"])
def list_issues():
    """List all issues, with optional status/label filters."""
    status_filter = request.args.get("status")
    label_filter = request.args.get("label")

    result = list(issues_store.values())

    # Apply optional filters
    if status_filter:
        result = [i for i in result if i["status"] == status_filter]
    if label_filter:
        result = [i for i in result if i["label"] == label_filter]

    return jsonify({"total": len(result), "issues": result})


# ---------------------------------------------------------------------------
# Route: PUT /issues/<id> — Close an Issue
# ---------------------------------------------------------------------------
# Marks the specified issue as "closed" by setting its status field and
# recording the closure timestamp. Returns 404 if the issue ID does not
# exist in the store.
@app.route("/issues/<int:issue_id>", methods=["PUT"])
def close_issue(issue_id: int):
    """Close an issue by setting its status to 'closed'."""
    issue = issues_store.get(issue_id)

    # Return 404 if the issue does not exist
    if issue is None:
        return jsonify({"error": "Issue not found"}), 404

    # Update the status and record the closure timestamp
    issue["status"] = "closed"
    issue["closed_at"] = datetime.now().isoformat()

    # -- GitHub Sync: Close Issue on GitHub --
    github_token = os.environ.get("GITHUB_TOKEN")
    github_repo = os.environ.get("GITHUB_REPO")
    
    if github_token and github_repo and github_token != "your_token_here":
        url = f"https://api.github.com/repos/{github_repo}/issues/{issue_id}"
        headers = {
            "Authorization": f"token {github_token}",
            "Accept": "application/vnd.github.v3+json"
        }
        try:
            resp = requests.patch(url, json={"state": "closed"}, headers=headers)
            if resp.status_code != 200:
                print(f"Failed to close GitHub issue: {resp.status_code} {resp.text}")
        except Exception as e:
            print(f"Error closing GitHub issue: {e}")

    return jsonify({"message": "Issue closed successfully", "issue": issue})
#fixed issue 1

# ---------------------------------------------------------------------------
# Route: GET /ui — Frontend UI
# ---------------------------------------------------------------------------
@app.route("/ui")
def frontend_ui():
    """Serve the frontend interface."""
    return render_template("index.html")


# ---------------------------------------------------------------------------
# Entry Point
# ---------------------------------------------------------------------------
# When run directly, the Flask development server starts on all interfaces
# at port 5000. Binding to 0.0.0.0 is necessary for the Ansible-deployed
# systemd service to accept connections from outside localhost.
if __name__ == "__main__":
    print("=" * 60)
    print("  Bug Tracking & Change Management System")
    print("  Running on http://0.0.0.0:5000")
    print("=" * 60)
    app.run(debug=False, host="0.0.0.0", port=5000)