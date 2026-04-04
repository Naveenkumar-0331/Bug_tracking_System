# Bug Tracking and Change Management System

## Overview

A Python Flask REST API for tracking bugs and managing software changes, deployed automatically using Ansible. The application uses an in-memory dictionary for storage and demonstrates core Software Configuration Management (SCM) practices including version control, automated testing, CI/CD pipelines, and infrastructure-as-code deployment.

## Tech Stack

| Tool         | Purpose                              | Version       |
|--------------|--------------------------------------|---------------|
| Python       | Application runtime                  | 3.10+         |
| Flask        | REST API framework                   | ≥2.3, <3.0    |
| pytest       | Automated testing framework          | ≥7.4, <8.0    |
| pytest-flask | Flask test client integration        | ≥1.3, <2.0    |
| Ansible      | Automated deployment & config mgmt   | latest (pip)  |
| systemd      | Linux service management             | Ubuntu 22.04  |
| Git          | Version control                      | 2.x           |
| GitHub Actions | CI/CD pipeline                     | —             |

## Project Structure

```
bug_tracking_system/
├── src/
│   ├── __init__.py              # Package initialiser
│   └── app.py                   # Flask application (4 API endpoints)
├── tests/
│   ├── __init__.py              # Package initialiser
│   └── test_app.py              # pytest test suite (5 test cases)
├── ansible/
│   ├── inventory                # Ansible inventory (localhost)
│   └── deploy.yml               # Ansible playbook (7 tasks + handler)
├── deploy/
│   └── run.sh                   # Shell deployment script
├── docs/
│   ├── SCMP.md                  # Full academic documentation (9 sections)
│   ├── scm_workflow_guide.md    # Git & SCM workflow commands
│   └── github_issues.md         # 10 sample GitHub Issues
├── .github/
│   └── workflows/
│       └── ci.yml               # GitHub Actions CI pipeline
├── .gitignore                   # Git ignore rules
├── requirements.txt             # Pinned Python dependencies
└── README.md                    # This file
```

## Setup

### Prerequisites

- Ubuntu 22.04 LTS with sudo access (for Ansible deployment)
- Python 3.10 or higher
- pip (Python package manager)

### Install Ansible

```bash
pip install --user ansible
ansible --version
```

### Install Project Dependencies

```bash
pip install -r requirements.txt
```

### Run the Application Locally

```bash
python src/app.py
# Server starts at http://127.0.0.1:5000
```

## Running Tests

```bash
pytest tests/ -v
```

**Expected output:**

```
tests/test_app.py::test_system_status      PASSED
tests/test_app.py::test_create_issue       PASSED
tests/test_app.py::test_list_issues        PASSED
tests/test_app.py::test_close_issue        PASSED
tests/test_app.py::test_close_nonexistent  PASSED

========================= 5 passed =========================
```

| Test Function            | What It Covers                                          |
|--------------------------|---------------------------------------------------------|
| `test_system_status`     | `GET /` returns 200 with system name, version, status   |
| `test_create_issue`      | `POST /issues` returns 201 with auto-assigned ID        |
| `test_list_issues`       | `GET /issues` lists created issues correctly            |
| `test_close_issue`       | `PUT /issues/1` sets status to `"closed"`               |
| `test_close_nonexistent` | `PUT /issues/999` returns 404                           |

## Deploying with Ansible

```bash
ansible-playbook -i ansible/inventory ansible/deploy.yml --ask-become-pass
```

You will be prompted for your sudo password. The playbook performs these tasks:

| #  | Task                          | Description                                                  |
|----|-------------------------------|--------------------------------------------------------------|
| 1  | Install system packages       | Installs `python3`, `python3-pip`, `python3-venv` via apt    |
| 2  | Create deploy directory       | Creates `/opt/bug-tracker/`                                  |
| 3  | Copy requirements.txt         | Places dependency file in the deploy directory               |
| 4  | Create virtualenv & install   | Creates venv at `/opt/bug-tracker/venv`, installs Flask      |
| 5  | Copy application              | Copies `src/app.py` to `/opt/bug-tracker/app.py`             |
| 6  | Create systemd service        | Writes `/etc/systemd/system/bug-tracker.service`             |
| 7  | Enable & start service        | Enables the service on boot and starts it immediately        |

**Verify the deployment:**

```bash
sudo systemctl status bug-tracker
curl http://localhost:5000/
```

## API Reference

| Method | Path              | Request Body                                                         | Response                                    |
|--------|-------------------|----------------------------------------------------------------------|---------------------------------------------|
| `GET`  | `/`               | —                                                                    | `200` — System name, version, status        |
| `POST` | `/issues`         | `{"title": "...", "description": "...", "label": "...", "priority": "..."}` | `201` — Created issue with assigned `id`    |
| `GET`  | `/issues`         | —                                                                    | `200` — List of all issues                  |
| `PUT`  | `/issues/<id>`    | —                                                                    | `200` — Closed issue / `404` — Not found    |

### Example Usage (curl)

```bash
# Check system status
curl http://127.0.0.1:5000/

# Create an issue
curl -X POST http://127.0.0.1:5000/issues \
  -H "Content-Type: application/json" \
  -d '{"title": "Login button broken", "label": "bug", "priority": "high"}'

# List all issues
curl http://127.0.0.1:5000/issues

# Close an issue
curl -X PUT http://127.0.0.1:5000/issues/1
```