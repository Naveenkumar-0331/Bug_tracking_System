"""
Test Suite for Bug Tracking & Change Management System
=======================================================
Uses pytest with Flask's built-in test client.

Exactly five test cases covering all four API endpoints:
  1. test_system_status     — GET / returns 200 with status info
  2. test_create_issue      — POST /issues returns 201 with assigned id
  3. test_list_issues       — GET /issues returns a list containing created issues
  4. test_close_issue       — PUT /issues/1 closes the issue
  5. test_close_nonexistent — PUT /issues/999 returns 404

Run with:  pytest tests/ -v
"""

import sys
import os
import pytest

# ---------------------------------------------------------------------------
# Ensure the project root is on the Python path so 'src' is importable
# ---------------------------------------------------------------------------
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from src.app import app, issues_store
import src.app as app_module


# ---------------------------------------------------------------------------
# Fixture — fresh test client with reset state
# ---------------------------------------------------------------------------
@pytest.fixture
def client():
    """Create a Flask test client and reset the in-memory store.

    This fixture runs before every test function, ensuring that each test
    starts with an empty issue store and the ID counter reset to 1.
    """
    app.config["TESTING"] = True

    # Reset the in-memory store and the auto-increment counter
    issues_store.clear()
    app_module.next_id = 1

    with app.test_client() as test_client:
        yield test_client


# ---------------------------------------------------------------------------
# Test 1: GET / — System Status
# ---------------------------------------------------------------------------
def test_system_status(client):
    """GET / returns 200 and a JSON body containing 'status'."""
    response = client.get("/")
    data = response.get_json()

    assert response.status_code == 200
    assert "status" in data
    assert data["status"] == "running"
    assert data["version"] == "1.0.0"


# ---------------------------------------------------------------------------
# Test 2: POST /issues — Create an Issue
# ---------------------------------------------------------------------------
def test_create_issue(client):
    """POST /issues with valid data returns 201 and the issue with an id."""
    payload = {
        "title": "Login button not working",
        "description": "The login button is unresponsive on Chrome.",
        "label": "bug",
        "priority": "high",
    }
    response = client.post("/issues", json=payload)
    data = response.get_json()

    assert response.status_code == 201
    assert "issue" in data
    assert data["issue"]["id"] == 1
    assert data["issue"]["title"] == "Login button not working"
    assert data["issue"]["status"] == "open"


# ---------------------------------------------------------------------------
# Test 3: GET /issues — List Issues
# ---------------------------------------------------------------------------
def test_list_issues(client):
    """After creating one issue, GET /issues returns a list containing it."""
    # Create one issue first
    client.post("/issues", json={"title": "Sample bug"})

    response = client.get("/issues")
    data = response.get_json()

    assert response.status_code == 200
    assert data["total"] == 1
    assert len(data["issues"]) == 1
    assert data["issues"][0]["title"] == "Sample bug"


# ---------------------------------------------------------------------------
# Test 4: PUT /issues/1 — Close an Issue
# ---------------------------------------------------------------------------
def test_close_issue(client):
    """PUT /issues/1 returns 200 and the issue status is 'closed'."""
    # Create an issue to close
    client.post("/issues", json={"title": "Bug to close"})

    response = client.put("/issues/1")
    data = response.get_json()

    assert response.status_code == 200
    assert data["issue"]["status"] == "closed"
    assert data["issue"]["closed_at"] is not None


# ---------------------------------------------------------------------------
# Test 5: PUT /issues/999 — Close Non-existent Issue
# ---------------------------------------------------------------------------
def test_close_nonexistent(client):
    """PUT /issues/999 returns 404 when the issue does not exist."""
    response = client.put("/issues/999")

    assert response.status_code == 404
    assert "error" in response.get_json()
