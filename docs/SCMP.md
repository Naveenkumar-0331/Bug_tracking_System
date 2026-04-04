# Bug Tracking and Change Management System with Automated Deployment Using Ansible

## Academic Project Documentation — Software Configuration Management (SCM)

---

## 1. Title of the Project

**Bug Tracking and Change Management System with Automated Deployment Using Ansible**

- **Course:** Software Configuration Management (SCM)
- **Semester:** 6
- **Technology Stack:** Python, Flask, pytest, Ansible, Git, GitHub, systemd

---

## 2. Introduction

Software Configuration Management (SCM) is a discipline within software engineering that focuses on systematically controlling, tracking, and managing changes to software artifacts throughout the entire software development lifecycle. As projects increase in scale and complexity, the absence of structured configuration management leads to chaos — lost changes, unreproducible builds, broken deployments, and poor collaboration.

This project presents a practical, end-to-end implementation of SCM principles through a **Bug Tracking and Change Management System**. Built as a RESTful API using Python Flask, the application serves as both the *subject* of configuration management and a *tool* for demonstrating it in action. The system tracks software bugs and change requests — the very artifacts that SCM seeks to manage.

What distinguishes this project from a simple CRUD application is the emphasis on the **full SCM pipeline**: the source code is version-controlled with Git, tested automatically with pytest, and deployed to a Linux server using **Ansible** — an industry-standard Infrastructure-as-Code (IaC) tool. By defining the entire server configuration (package installation, virtual environment setup, systemd service creation) as declarative YAML playbooks, the project demonstrates that SCM extends beyond source code to encompass the deployment environment itself.

This document provides a comprehensive academic analysis of the SCM plan, configuration items, SCM activities, and outcomes achieved through the project.

---

## 3. Problem Statement

In many software development teams, particularly those new to engineering discipline, the following problems are common:

1. **Uncontrolled Source Code Changes:** Developers modify files directly without any history of what changed, when, or why. When a bug is introduced, there is no way to trace it back to a specific commit or developer, making debugging time-consuming and error-prone.

2. **Informal Bug Tracking:** Bugs and feature requests are communicated informally through emails, chat messages, or verbal discussions. This leads to lost reports, duplicated effort, and no systematic way to prioritise or track resolution progress.

3. **Manual, Error-Prone Deployments:** Applications are deployed by manually SSH-ing into servers, installing dependencies by hand, and starting processes from the command line. This approach is unrepeatable, undocumented, and prone to human error — especially when deploying across multiple servers or environments (development, staging, production).

4. **Configuration Drift:** When servers are configured manually, each environment gradually diverges from the intended state. One server might have Python 3.10 while another has 3.8; one might have a critical security patch while another does not. This "configuration drift" causes mysterious bugs that only appear in certain environments.

5. **Lack of Reproducibility:** Without automated build and deployment scripts, it is impossible to reproduce the exact production environment for debugging, and new team members spend hours setting up their development environments.

6. **No Audit Trail:** Without version control and change control processes, there is no accountability — it is impossible to audit who approved a change, what testing was performed, and whether the change followed the team's quality standards.

This project addresses all six problems by implementing a complete SCM pipeline that covers version control (Git), change control (Pull Requests), automated testing (pytest), and automated deployment (Ansible).

---

## 4. Objectives

The primary objectives of this project are:

1. **Design and implement a functional Bug Tracking API** using Python Flask with in-memory storage, providing endpoints for creating, listing, and closing issues.

2. **Demonstrate version control best practices** using Git, including a branching strategy (Git Flow), conventional commit messages, and semantic versioning with tags.

3. **Implement automated testing** using pytest with Flask's built-in test client, covering all API endpoints with isolated, repeatable test cases.

4. **Automate server deployment using Ansible** — write declarative playbooks that install system packages, create Python virtual environments, deploy the application, configure a systemd service, and enable the service on boot.

5. **Demonstrate Infrastructure-as-Code (IaC)** by placing the Ansible playbook and inventory under the same version control (Git) as the application source code, ensuring that both the software *and* its deployment environment are managed as configuration items.

6. **Implement change control processes** using GitHub Pull Requests with code review, linked to GitHub Issues for traceability.

7. **Perform configuration audits** — both Functional (FCA) and Physical (PCA) — to verify that the delivered system matches its documentation and requirements.

8. **Document all SCM activities** in an academic format suitable for a semester project submission.

---

## 5. Project Description

### 5.1 System Overview

The Bug Tracking and Change Management System is a lightweight REST API that allows users to:

- Check the system's health, version, and issue statistics
- Create new bug reports with title, description, label, and priority
- List all tracked issues with optional filtering
- Close resolved issues by updating their status

The application runs as a systemd service on Ubuntu 22.04, deployed and managed entirely through Ansible.

### 5.2 API Endpoints

| Method | Endpoint         | Description                                   | Status Code |
|--------|------------------|-----------------------------------------------|-------------|
| `GET`  | `/`              | Return system name, version, and status       | `200`       |
| `POST` | `/issues`        | Create a new issue                            | `201`       |
| `GET`  | `/issues`        | List all issues (optional status/label filter)| `200`       |
| `PUT`  | `/issues/<id>`   | Close an issue (set status to "closed")       | `200`/`404` |

### 5.3 Technology Stack

| Component        | Technology          | Purpose                                        |
|------------------|---------------------|------------------------------------------------|
| Language         | Python 3.10+        | Core application development                   |
| Web Framework    | Flask ≥2.3          | REST API implementation                        |
| Version Control  | Git                 | Source code and configuration management        |
| Collaboration    | GitHub              | Repository hosting, PRs, and code review       |
| Issue Tracking   | GitHub Issues       | Bug tracking and change request management     |
| Testing          | pytest ≥7.4         | Automated unit and integration testing         |
| Test Integration | pytest-flask ≥1.3   | Flask test client integration                  |
| Deployment       | Ansible (pip)       | Automated server provisioning and deployment   |
| Service Manager  | systemd             | Linux process management (auto-restart, boot)  |
| CI/CD            | GitHub Actions      | Automated build-test pipeline on push/PR       |

### 5.4 Architecture Diagram

```
┌──────────────────────────────────────────────────────────────────────┐
│                           CLIENT LAYER                                │
│                  (Browser / Postman / curl / CI tests)                │
└─────────────────────────────┬────────────────────────────────────────┘
                              │  HTTP Requests (JSON over REST)
                              ▼
┌──────────────────────────────────────────────────────────────────────┐
│                       FLASK APPLICATION (app.py)                      │
│  ┌────────────┐  ┌──────────────┐  ┌────────────┐  ┌─────────────┐ │
│  │   Routes    │  │  Validation  │  │  Business   │  │  Response   │ │
│  │  (4 endpts) │  │   Logic      │  │   Logic     │  │ Formatting  │ │
│  └────────────┘  └──────────────┘  └────────────┘  └─────────────┘ │
└─────────────────────────────┬────────────────────────────────────────┘
                              │
                              ▼
┌──────────────────────────────────────────────────────────────────────┐
│                     IN-MEMORY DATA STORE                              │
│               (Python dict — key: int ID, value: issue dict)          │
└──────────────────────────────────────────────────────────────────────┘

┌──────────────────────────────────────────────────────────────────────┐
│                   DEPLOYMENT LAYER (Ansible)                          │
│  ┌────────────┐  ┌──────────────┐  ┌────────────┐  ┌─────────────┐ │
│  │  apt pkgs   │  │  virtualenv  │  │  pip deps   │  │  systemd    │ │
│  │ python3,pip │  │ /opt/bug-    │  │ flask,etc.  │  │  service    │ │
│  │  venv       │  │ tracker/venv │  │             │  │  unit file  │ │
│  └────────────┘  └──────────────┘  └────────────┘  └─────────────┘ │
└──────────────────────────────────────────────────────────────────────┘
```

### 5.5 Project Structure

```
bug_tracking_system/
├── src/
│   ├── __init__.py              # Package initialiser
│   └── app.py                   # Flask application (4 API endpoints)
├── tests/
│   ├── __init__.py              # Package initialiser
│   └── test_app.py              # pytest test suite (5 test cases)
├── ansible/
│   ├── inventory                # Ansible inventory (localhost, local connection)
│   └── deploy.yml               # Ansible playbook (7 tasks + handler)
├── deploy/
│   └── run.sh                   # Shell deployment script
├── docs/
│   ├── SCMP.md                  # This academic documentation
│   ├── scm_workflow_guide.md    # Git & SCM workflow commands
│   └── github_issues.md         # Sample GitHub Issues
├── .github/
│   └── workflows/
│       └── ci.yml               # GitHub Actions CI pipeline
├── .gitignore                   # Git ignore rules
├── requirements.txt             # Pinned Python dependencies
└── README.md                    # Project overview and quick-start guide
```

---

## 6. Software Configuration Management Plan (SCMP)

The Software Configuration Management Plan (SCMP) defines the tools, artifacts, and processes used to manage the configuration of this project throughout its lifecycle. This plan follows principles from **IEEE Std 828-2012** (*IEEE Standard for Configuration Management in Systems and Software Engineering*).

### 6.1 SCM Tools Used

| Tool             | Category                  | Role in the Project                                                |
|------------------|---------------------------|--------------------------------------------------------------------|
| **Git**          | Version Control           | Tracks all changes to source code, tests, configuration files, and documentation. Provides branching, merging, tagging, and full commit history. |
| **GitHub**       | Collaboration Platform    | Hosts the central repository. Provides Pull Requests for code review, Issues for bug tracking, and Actions for CI/CD automation. |
| **GitHub Issues**| Issue & Change Tracking   | Each bug report and feature request is logged as a GitHub Issue with labels (`bug`, `enhancement`, `documentation`) and priorities. Issues are linked to Pull Requests for traceability. |
| **GitHub Actions**| CI/CD Pipeline           | Automates the build-and-test cycle. On every push or Pull Request, the pipeline checks out the code, installs dependencies, runs pytest, and reports pass/fail status. |
| **pytest**       | Test Automation           | Runs 5 automated test cases covering all 4 API endpoints. Ensures that no regression is introduced when code is modified. |
| **Ansible**      | Configuration Management & Deployment | Automates the provisioning and deployment of the application on Ubuntu 22.04. Manages system packages (apt), Python virtual environments, application file placement, and systemd service configuration — all defined as declarative YAML. |
| **systemd**      | Service Management        | Manages the Flask application as a Linux background service with automatic restart on failure and start on boot. |
| **pip / venv**   | Dependency Management     | Manages Python package dependencies in isolated virtual environments to prevent conflicts and ensure reproducibility. |

### 6.2 Configuration Items (CIs)

A **Configuration Item (CI)** is any artifact that is placed under formal SCM control. Changes to CIs must be tracked, reviewed, and approved through the change control process.

#### 6.2.1 Source Code

| File               | Description                                       | Baseline |
|--------------------|---------------------------------------------------|----------|
| `src/app.py`       | Main Flask application with 4 REST API endpoints  | v1.0.0   |
| `src/__init__.py`  | Python package initialiser for the src module     | v1.0.0   |

The source code is the primary configuration item. Every change to these files must go through a Pull Request with at least one code review approval before merging.

#### 6.2.2 Database Schema

This project uses an **in-memory Python dictionary** (`issues_store: dict[int, dict]`) as its data store. While there is no physical database or SQL schema file, the data structure itself is a logical configuration item:

| Field         | Type     | Description                          |
|---------------|----------|--------------------------------------|
| `id`          | `int`    | Auto-incremented unique identifier   |
| `title`       | `str`    | Issue title (required)               |
| `description` | `str`    | Detailed description (optional)      |
| `label`       | `str`    | Category: bug, feature, enhancement  |
| `priority`    | `str`    | Severity: low, medium, high, critical|
| `status`      | `str`    | Lifecycle state: open, closed        |
| `created_at`  | `str`    | ISO 8601 timestamp of creation       |
| `closed_at`   | `str`    | ISO 8601 timestamp of closure / null |

Any change to this schema (adding or removing fields) affects multiple CIs (source code, tests, documentation, API responses) and must be managed as a formal change request.

#### 6.2.3 Documentation

| File                          | Description                                    |
|-------------------------------|------------------------------------------------|
| `docs/SCMP.md`               | This academic report                           |
| `docs/scm_workflow_guide.md` | Step-by-step Git and SCM workflow commands      |
| `docs/github_issues.md`      | Sample GitHub Issues for the case study         |
| `README.md`                  | Project overview, setup, API reference          |

Documentation is versioned alongside the code to ensure consistency. When code changes alter the API behaviour, the corresponding documentation CIs must be updated in the same Pull Request.

#### 6.2.4 Test Cases

| File                | Test Cases | Description                                              |
|---------------------|------------|----------------------------------------------------------|
| `tests/test_app.py` | 5          | Covers system status, issue creation, listing, closing, and 404 handling |

| Test Function            | Endpoint Tested    | What It Verifies                           |
|--------------------------|--------------------|--------------------------------------------|
| `test_system_status`     | `GET /`            | Returns 200 with JSON containing `status`  |
| `test_create_issue`      | `POST /issues`     | Returns 201 with auto-assigned `id`        |
| `test_list_issues`       | `GET /issues`      | Returns a list containing created issues   |
| `test_close_issue`       | `PUT /issues/1`    | Returns 200, status becomes `"closed"`     |
| `test_close_nonexistent` | `PUT /issues/999`  | Returns 404 for non-existent issue         |

Test cases use a `client` fixture that resets the in-memory store before each test, ensuring complete isolation between tests.

#### 6.2.5 Build Scripts

| File                              | Type             | Description                                           |
|-----------------------------------|------------------|-------------------------------------------------------|
| `ansible/inventory`              | Ansible Inventory | Defines target hosts (localhost with local connection)|
| `ansible/deploy.yml`            | Ansible Playbook  | 7 deployment tasks + 1 systemd reload handler         |
| `deploy/run.sh`                 | Shell Script      | Local deployment with venv setup                      |
| `requirements.txt`              | Dependency Manifest| Pinned Python packages: Flask, pytest, pytest-flask   |
| `.github/workflows/ci.yml`      | CI/CD Config      | GitHub Actions pipeline for automated testing         |
| `.gitignore`                     | Repository Config  | Excludes compiled files, caches, virtual environments |

**Ansible Playbook Tasks Breakdown:**

| # | Task                                | Ansible Module | Description                                          |
|---|-------------------------------------|----------------|------------------------------------------------------|
| 1 | Install system packages             | `apt`          | Installs python3, python3-pip, python3-venv          |
| 2 | Create deployment directory         | `file`         | Creates `/opt/bug-tracker/`                          |
| 3 | Copy requirements.txt              | `copy`         | Places dependency file in the deploy directory       |
| 4 | Create virtualenv & install deps    | `pip`          | Creates venv, installs Flask from requirements.txt   |
| 5 | Copy application                    | `copy`         | Copies `src/app.py` to `/opt/bug-tracker/app.py`     |
| 6 | Create systemd service unit         | `copy`         | Writes `/etc/systemd/system/bug-tracker.service`     |
| 7 | Enable & start service              | `systemd`      | Enables on boot, starts the service immediately      |
| H | Reload systemd (handler)            | `systemd`      | Triggered when the unit file changes                 |

---

## 7. SCM Activities

### 7.1 Version Control

**Tool:** Git + GitHub

Version control is the foundation of all SCM activities. Every file in the project — source code, tests, Ansible playbooks, documentation — is tracked in a Git repository hosted on GitHub.

**Branching Strategy (Git Flow):**

```
main ─────────────────────●─────────────── stable releases (tagged)
                         ╱
develop ────●────●──────●───────────────── integration branch
           ╱    ╱      ╱
feature/  ●────●      ╱                   feature branches
                     ╱
bugfix/             ●                      bug fix branches
```

| Branch Type     | Naming Convention     | Purpose                                    |
|-----------------|-----------------------|--------------------------------------------|
| `main`          | `main`                | Production-ready, tagged releases only     |
| `develop`       | `develop`             | Integration of all completed features      |
| `feature/*`     | `feature/add-ansible` | New feature development                    |
| `bugfix/*`      | `bugfix/fix-404`      | Bug fixes referenced by issue number       |
| `release/*`     | `release/v1.0.0`      | Release preparation and final testing      |
| `hotfix/*`      | `hotfix/urgent-fix`   | Emergency fixes applied directly to main   |

**Commit Message Convention (Conventional Commits):**

```
feat: add Ansible playbook for automated deployment
fix: return 404 for non-existent issue in PUT endpoint
test: add test_close_nonexistent test case
docs: update README with Ansible deployment instructions
chore: pin Flask version to >=2.3,<3.0
```

**Tagging and Semantic Versioning:**

| Tag      | Meaning                                    |
|----------|---------------------------------------------|
| `v0.1.0` | Initial API with basic CRUD endpoints       |
| `v0.2.0` | Automated tests added                       |
| `v0.3.0` | Ansible deployment added                    |
| `v1.0.0` | Complete project with docs and CI/CD        |

### 7.2 Change Control Process

**Tool:** GitHub Issues + GitHub Pull Requests

The change control process ensures that every modification to the codebase is requested, reviewed, approved, and documented before it is integrated.

**Change Control Workflow:**

```
┌─────────────────┐     ┌─────────────────┐     ┌─────────────────┐
│  1. CREATE ISSUE │────▶│ 2. CREATE BRANCH │────▶│ 3. DEVELOP &    │
│  (bug report or  │     │ (feature/bugfix   │     │    COMMIT       │
│   change request)│     │   from develop)   │     │                 │
└─────────────────┘     └─────────────────┘     └────────┬────────┘
                                                          │
┌─────────────────┐     ┌─────────────────┐     ┌────────▼────────┐
│  6. MERGE &      │◀────│ 5. APPROVE PR    │◀────│ 4. OPEN PULL    │
│    CLOSE ISSUE   │     │ (code review     │     │    REQUEST      │
│                  │     │  passes)         │     │ (link to issue) │
└─────────────────┘     └─────────────────┘     └─────────────────┘
```

**Change Control Board (CCB) Roles:**

| Role          | Responsibility                                          |
|---------------|---------------------------------------------------------|
| Developer     | Creates the feature/bugfix branch, writes code, opens PR|
| Reviewer      | Reviews the code, checks tests, approves or requests changes |
| Integrator    | Merges the approved PR into develop, closes the linked issue |

**Traceability:**

Pull Requests include keywords like `closes #3` or `fixes #7` in their description. When the PR is merged, GitHub automatically closes the linked issue, creating a traceable audit trail from issue → PR → commit → merge.

### 7.3 Configuration Audits

Configuration audits verify that the delivered software product matches its requirements and that all configuration items are present and consistent.

#### Functional Configuration Audit (FCA)

The FCA verifies that the system *performs* as documented. It answers the question: *"Does the software do what the documentation says it does?"*

| Audit Check                             | Verification Method           | Result |
|-----------------------------------------|-------------------------------|--------|
| `GET /` returns system name and version | `test_system_status` (pytest) | ✅ Pass |
| `POST /issues` creates issue with ID    | `test_create_issue` (pytest)  | ✅ Pass |
| `GET /issues` lists created issues      | `test_list_issues` (pytest)   | ✅ Pass |
| `PUT /issues/1` closes the issue        | `test_close_issue` (pytest)   | ✅ Pass |
| `PUT /issues/999` returns 404           | `test_close_nonexistent` (pytest) | ✅ Pass |
| Ansible deploys and starts the service  | `systemctl status bug-tracker`| ✅ Pass |

#### Physical Configuration Audit (PCA)

The PCA verifies that all configuration items are *present* and *consistent*. It answers: *"Is the delivered product complete?"*

| Audit Check                                  | Verification Method               | Result |
|----------------------------------------------|-----------------------------------|--------|
| All source files present in repository       | `git ls-files`                    | ✅ Pass |
| `requirements.txt` matches installed packages| `pip freeze` comparison           | ✅ Pass |
| README documents all 4 endpoints             | Manual review                     | ✅ Pass |
| Ansible playbook matches deployed state      | Run playbook (idempotent check)   | ✅ Pass |
| Test count matches documentation             | `pytest --collect-only`           | ✅ Pass |
| Version tag matches README version           | Compare `git tag` with `v1.0.0`   | ✅ Pass |

### 7.4 Build and Release Management

#### Build Process

```
Step 1: Install dependencies
    $ pip install -r requirements.txt

Step 2: Run automated test suite
    $ pytest tests/ -v

Step 3: If all 5 tests pass → BUILD SUCCESSFUL
        If any test fails  → BUILD FAILED (block merge)
```

The CI/CD pipeline (GitHub Actions) automates this process on every push and Pull Request. A failed build blocks the Pull Request from being merged, enforcing quality gates.

#### Release Process

```
Step 1: Create release branch from develop
    $ git checkout -b release/v1.0.0 develop

Step 2: Final testing and documentation review
    $ pytest tests/ -v (all tests must pass)

Step 3: Merge into main
    $ git checkout main
    $ git merge release/v1.0.0

Step 4: Tag the release
    $ git tag -a v1.0.0 -m "Release v1.0.0 — complete project"

Step 5: Deploy using Ansible
    $ ansible-playbook -i ansible/inventory ansible/deploy.yml --ask-become-pass

Step 6: Verify deployment
    $ sudo systemctl status bug-tracker
    $ curl http://localhost:5000/

Step 7: Merge release branch back into develop
    $ git checkout develop
    $ git merge release/v1.0.0
```

#### Ansible Deployment Workflow

```
Developer Machine                          Target Server (Ubuntu 22.04)
┌───────────────────┐                     ┌──────────────────────────┐
│ ansible-playbook   │ ──── SSH/local ───▶ │ 1. apt install python3   │
│ -i inventory       │                     │ 2. python3 -m venv       │
│ deploy.yml         │                     │ 3. pip install flask     │
│                    │                     │ 4. copy app.py           │
│                    │                     │ 5. create systemd unit   │
│                    │                     │ 6. systemctl enable+start│
└───────────────────┘                     └──────────────────────────┘
```

**Key Property — Idempotency:** Ansible playbooks are idempotent. Running the playbook again after a successful deployment will produce no changes (all tasks report `ok` instead of `changed`). This prevents configuration drift and makes it safe to re-run the playbook at any time.

---

## 8. Results & Outcomes

### 8.1 System Functionality

The implemented system successfully provides all specified features:

| Feature                          | Status    | Evidence                                   |
|----------------------------------|-----------|---------------------------------------------|
| System status endpoint           | ✅ Working | `GET /` returns name, version, status       |
| Create new issues                | ✅ Working | `POST /issues` returns 201 with assigned ID |
| List all issues                  | ✅ Working | `GET /issues` returns issue list            |
| Close an issue                   | ✅ Working | `PUT /issues/1` sets status to "closed"     |
| Handle non-existent issues       | ✅ Working | `PUT /issues/999` returns 404               |
| Automated deployment via Ansible | ✅ Working | Playbook provisions and starts the service  |

### 8.2 Test Results

```
tests/test_app.py::test_system_status      PASSED    [20%]
tests/test_app.py::test_create_issue       PASSED    [40%]
tests/test_app.py::test_list_issues        PASSED    [60%]
tests/test_app.py::test_close_issue        PASSED    [80%]
tests/test_app.py::test_close_nonexistent  PASSED    [100%]

========================= 5 passed =========================
```

### 8.3 SCM Practices Demonstrated

| SCM Activity              | Tool / Method                            | Outcome                                     |
|---------------------------|------------------------------------------|----------------------------------------------|
| Version Control           | Git + GitHub                             | Complete commit history with branching       |
| Branching Strategy        | Git Flow (main, develop, feature/*)      | Parallel development without conflicts       |
| Change Control            | GitHub Issues + Pull Requests            | Every change reviewed and traceable          |
| Automated Testing         | pytest (5 test cases)                    | All tests passing, regressions caught early  |
| CI/CD                     | GitHub Actions                           | Automated test execution on every push       |
| Deployment Automation     | Ansible playbook (7 tasks + handler)     | One-command deployment to Ubuntu 22.04       |
| Infrastructure as Code    | Ansible inventory + deploy.yml in Git    | Server config versioned alongside code       |
| Configuration Audits      | FCA (pytest) + PCA (manual + git)        | Software matches documentation               |
| Release Management        | Semantic versioning + Git tags           | Clear release history (v0.1.0 → v1.0.0)     |

### 8.4 Key Metrics

| Metric                    | Value                |
|---------------------------|----------------------|
| Total API endpoints       | 4                    |
| Total test cases          | 5                    |
| Test pass rate             | 100%                 |
| Ansible playbook tasks    | 7 + 1 handler        |
| Configuration items       | 15 files under SCM   |
| Lines of application code | ~130                 |
| Lines of test code        | ~110                 |
| Lines of Ansible YAML     | ~120                 |

---

## 9. Conclusion

This project successfully demonstrates the practical application of Software Configuration Management (SCM) principles through a complete, working Bug Tracking and Change Management System with automated deployment using Ansible.

**Key findings and takeaways:**

1. **Version Control is Non-Negotiable.** Git provides the fundamental ability to track every change, revert mistakes, and collaborate safely. Without it, even a small project quickly becomes unmanageable.

2. **Branching Strategies Enable Parallel Development.** The Git Flow model allows multiple features and bug fixes to be developed simultaneously without destabilising the main codebase. Feature branches isolate work-in-progress, and merge-via-Pull-Request ensures quality control.

3. **Change Control Provides Traceability.** By linking every code change (Pull Request) to a formal change request (GitHub Issue), the project creates a complete audit trail. Any reviewer can trace from a deployed feature back to the original request, the developer who implemented it, and the reviewer who approved it.

4. **Automated Testing is the Safety Net.** The 5-test pytest suite runs in under one second and catches regressions immediately. Integrating tests into the CI/CD pipeline means no broken code can reach the main branch — the build is automatically blocked.

5. **Ansible Extends SCM to Infrastructure.** The most significant academic insight from this project is that SCM is not limited to source code. By defining the deployment environment as Ansible YAML (which packages to install, what Python version to use, how to configure systemd), the project demonstrates **Infrastructure-as-Code** — a modern SCM practice where the server configuration is version-controlled, reviewable, and reproducible, just like the application code.

6. **Idempotency Prevents Configuration Drift.** Ansible's idempotent design means the playbook can be run repeatedly with the same result. This eliminates configuration drift — the gradual, invisible divergence between servers that is one of the most common causes of production incidents.

7. **Documentation Completes the SCM Lifecycle.** Comprehensive documentation — from README to API reference to this academic report — ensures that the project's SCM processes are understood, reproducible, and auditable by any team member or evaluator.

**In summary,** this project proves that adopting a disciplined SCM approach — even for a relatively small application — produces measurable benefits in code quality, deployment reliability, team accountability, and project predictability. The combination of Git (version control), pytest (quality assurance), and Ansible (deployment automation) provides a modern, industry-aligned SCM toolchain that scales naturally from academic projects to enterprise-grade software systems.

---

## References

1. Pressman, R. S. (2014). *Software Engineering: A Practitioner's Approach* (8th ed.). McGraw-Hill Education.
2. Sommerville, I. (2015). *Software Engineering* (10th ed.). Pearson Education.
3. IEEE Std 828-2012. *IEEE Standard for Configuration Management in Systems and Software Engineering*. IEEE Computer Society.
4. Chacon, S., & Straub, B. (2014). *Pro Git* (2nd ed.). Apress. Available at: https://git-scm.com/book
5. Ansible Documentation. (2024). *Ansible User Guide*. Red Hat. Available at: https://docs.ansible.com/
6. GitHub Docs. (2024). *GitHub Flow*. Available at: https://docs.github.com/en/get-started/quickstart/github-flow
7. Conventional Commits. (2024). *Conventional Commits Specification v1.0.0*. Available at: https://www.conventionalcommits.org
8. Humble, J., & Farley, D. (2010). *Continuous Delivery: Reliable Software Releases through Build, Test, and Deployment Automation*. Addison-Wesley.
9. Morris, K. (2016). *Infrastructure as Code: Managing Servers in the Cloud*. O'Reilly Media.

---
