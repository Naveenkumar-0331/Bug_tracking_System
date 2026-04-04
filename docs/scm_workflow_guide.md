# Git & SCM Workflow Guide

A step-by-step guide to demonstrate Software Configuration Management (SCM) practices using Git and GitHub for the **Bug Tracking & Change Management System**.

---

## 1. Initialize the Repository

```bash
# Navigate to the project directory
cd bug_tracking_system

# Initialize a new Git repository
git init

# Add all project files to staging
git add .

# Create the initial commit
git commit -m "Initial commit: Bug Tracking SCM System with Flask, pytest, and Ansible"
```

---

## 2. Connect to GitHub

```bash
# Create a new repository on GitHub (via browser or GitHub CLI)
# Then connect your local repo:

git remote add origin https://github.com/<your-username>/bug_tracking_system.git

# Rename branch to main (if needed)
git branch -M main

# Push the main branch
git push -u origin main
```

---

## 3. Branching Strategy

We follow a simplified **Git Flow** model:

| Branch          | Purpose                                     |
|-----------------|---------------------------------------------|
| `main`          | Stable, production-ready code               |
| `develop`       | Integration branch for features             |
| `feature/*`     | New feature development                     |
| `bugfix/*`      | Bug fixes                                   |
| `release/*`     | Release preparation                         |
| `hotfix/*`      | Critical production fixes                   |

### Create the develop branch

```bash
git checkout -b develop
git push -u origin develop
```

---

## 4. Feature Development Workflow

### Step 4.1 – Create a feature branch

```bash
# Always branch from develop
git checkout develop
git pull origin develop

# Create a feature branch
git checkout -b feature/add-search-endpoint
```

### Step 4.2 – Make changes and commit

```bash
# Edit files...
# Then stage and commit with descriptive messages

git add src/app.py
git commit -m "feat: add GET /issues/search endpoint for keyword search"

git add tests/test_app.py
git commit -m "test: add test cases for search endpoint"
```

### Step 4.3 – Push the feature branch

```bash
git push -u origin feature/add-search-endpoint
```

### Step 4.4 – Create a Pull Request (PR)

1. Go to your GitHub repository
2. Click **"Compare & pull request"**
3. Set base branch to `develop`
4. Add a descriptive title and description
5. Reference the related issue: `closes #2`
6. Submit the Pull Request

### Step 4.5 – Merge the Pull Request

After the PR is reviewed and approved:

1. Click **"Merge pull request"** on GitHub
2. Delete the feature branch on GitHub
3. Update your local repository:

```bash
git checkout develop
git pull origin develop
git branch -d feature/add-search-endpoint
```

---

## 5. Bug Fix Workflow

```bash
# Create a bugfix branch from develop
git checkout develop
git checkout -b bugfix/fix-issue-validation

# Fix the bug and commit
git add src/app.py
git commit -m "fix: validate priority field in create issue endpoint (closes #1)"

# Push and create PR (same process as feature)
git push -u origin bugfix/fix-issue-validation
```

Then create a PR targeting `develop`, get it reviewed, and merge.

---

## 6. Release Workflow

### Step 6.1 – Create a release branch

```bash
git checkout develop
git checkout -b release/v1.0.0

# Make final adjustments (version bumps, docs updates)
git commit -am "chore: prepare release v1.0.0"
```

### Step 6.2 – Merge into main and tag

```bash
# Merge release into main
git checkout main
git merge release/v1.0.0

# Create a release tag
git tag -a v1.0.0 -m "Release v1.0.0 — Complete system with Ansible deployment"
git push origin main --tags

# Also merge back into develop
git checkout develop
git merge release/v1.0.0
git push origin develop

# Delete the release branch
git branch -d release/v1.0.0
```

---

## 7. Hotfix Workflow (Emergency Fixes)

```bash
# Branch from main for critical fixes
git checkout main
git checkout -b hotfix/fix-critical-crash

# Apply the fix
git commit -am "hotfix: fix crash when issue ID is zero"

# Merge into main and tag
git checkout main
git merge hotfix/fix-critical-crash
git tag -a v1.0.1 -m "Hotfix v1.0.1 — Critical crash fix"
git push origin main --tags

# Merge into develop
git checkout develop
git merge hotfix/fix-critical-crash
git push origin develop

# Cleanup
git branch -d hotfix/fix-critical-crash
```

---

## 8. Commit Message Convention

Follow the **Conventional Commits** format:

| Prefix     | Purpose                          | Example                                         |
|------------|----------------------------------|-------------------------------------------------|
| `feat:`    | New feature                      | `feat: add issue search endpoint`               |
| `fix:`     | Bug fix                          | `fix: handle missing title in POST /issues`     |
| `test:`    | Adding/updating tests            | `test: add test for close endpoint`             |
| `docs:`    | Documentation changes            | `docs: update README with Ansible instructions` |
| `chore:`   | Maintenance tasks                | `chore: update requirements.txt`                |
| `refactor:`| Code refactoring                 | `refactor: extract validation into helper`      |

---

## 9. Useful Git Commands

```bash
# View commit history
git log --oneline --graph --all

# View current branch
git branch

# View all branches (including remote)
git branch -a

# Check status
git status

# View differences
git diff

# Stash changes temporarily
git stash
git stash pop

# Undo last commit (keep changes)
git reset --soft HEAD~1
```

---

## 10. GitHub Issues Integration

Reference issues in commit messages to auto-link them:

```bash
git commit -m "fix: resolve login validation error (closes #3)"
git commit -m "feat: add priority filter to list endpoint (ref #7)"
```

Keywords that auto-close issues: `closes`, `fixes`, `resolves`

---

## Summary of SCM Workflow

```
main ─────────────────────────────────── (stable releases)
  │                    ▲         ▲
  ▼                    │         │
develop ──────────────────────── (integration)
  │        ▲     │        ▲
  ▼        │     ▼        │
feature/*  │   bugfix/*   │
           │              │
     (merge via PR) (merge via PR)
```
