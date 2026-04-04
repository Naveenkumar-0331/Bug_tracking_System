# GitHub Issues — Sample Content

Below are **10 realistic GitHub Issues** to be created in the project repository. These demonstrate how bug tracking and change management work in a real SCM workflow.

---

## Issue #1: API returns 500 on empty request body

| Field       | Value                                                                 |
|-------------|-----------------------------------------------------------------------|
| **Title**   | API returns 500 on empty request body                                 |
| **Label**   | `bug`                                                                 |
| **Priority**| 🔴 Critical                                                           |
| **Description** | When sending a POST request to `/issues` with an empty body, the server responds with a 500 Internal Server Error instead of a meaningful 400 Bad Request error. This needs to be handled gracefully with proper error messages. |

**Steps to Reproduce:**
1. Send `POST /issues` with no JSON body
2. Observe a 500 error instead of 400

**Expected:** Return `{"error": "Title is required"}` with status 400.

---

## Issue #2: Add search functionality for issues

| Field       | Value                                                                 |
|-------------|-----------------------------------------------------------------------|
| **Title**   | Add search functionality for issues                                   |
| **Label**   | `feature`                                                             |
| **Priority**| 🟡 Medium                                                             |
| **Description** | Users should be able to search issues by keyword. Add a `GET /issues/search?q=keyword` endpoint that searches across title and description fields. |

**Acceptance Criteria:**
- Search is case-insensitive
- Returns matching issues in JSON format
- Returns empty list if no matches

---

## Issue #3: Issue status not updating correctly when reopened

| Field       | Value                                                                 |
|-------------|-----------------------------------------------------------------------|
| **Title**   | Issue status not updating correctly when reopened                     |
| **Label**   | `bug`                                                                 |
| **Priority**| 🟠 High                                                               |
| **Description** | When a closed issue is reopened (PUT `/issues/<id>` with `status: "open"`), the `closed_at` field is not being cleared. It should be set to `null` when an issue is reopened. |

**Steps to Reproduce:**
1. Create an issue
2. Close it (PUT with `status: closed`)
3. Reopen it (PUT with `status: open`)
4. Observe `closed_at` still has the old timestamp

---

## Issue #4: Add pagination to issue listing

| Field       | Value                                                                 |
|-------------|-----------------------------------------------------------------------|
| **Title**   | Add pagination to issue listing                                       |
| **Label**   | `enhancement`                                                         |
| **Priority**| 🟡 Medium                                                             |
| **Description** | When there are many issues, the `GET /issues` endpoint returns all of them at once. Implement pagination with `page` and `per_page` query parameters. Default should be page=1, per_page=10. |

---

## Issue #5: Write Ansible deployment documentation

| Field       | Value                                                                 |
|-------------|-----------------------------------------------------------------------|
| **Title**   | Write Ansible deployment documentation                                |
| **Label**   | `documentation`                                                       |
| **Priority**| 🟢 Low                                                                |
| **Description** | Create comprehensive Ansible deployment documentation in the `docs/` folder covering how to deploy the application using the Ansible playbook on Ubuntu 22.04. Include prerequisites, commands, and troubleshooting tips. |

---

## Issue #6: API returns 200 for invalid issue ID format

| Field       | Value                                                                 |
|-------------|-----------------------------------------------------------------------|
| **Title**   | API returns 200 for invalid issue ID format                           |
| **Label**   | `bug`                                                                 |
| **Priority**| 🟡 Medium                                                             |
| **Description** | Passing a non-integer value as issue ID (e.g., `GET /issues/abc`) should return a 400 Bad Request, but currently it causes an unhandled error. Input validation should be added for route parameters. |

---

## Issue #7: Add priority-based sorting to issue list

| Field       | Value                                                                 |
|-------------|-----------------------------------------------------------------------|
| **Title**   | Add priority-based sorting to issue list                              |
| **Label**   | `feature`                                                             |
| **Priority**| 🟡 Medium                                                             |
| **Description** | Allow sorting issues by priority in the `GET /issues` endpoint. Add a `sort_by=priority` query parameter with optional `order=asc|desc`. Priority order: critical > high > medium > low. |

---

## Issue #8: Closed issues count is incorrect on dashboard

| Field       | Value                                                                 |
|-------------|-----------------------------------------------------------------------|
| **Title**   | Closed issues count is incorrect on dashboard                         |
| **Label**   | `bug`                                                                 |
| **Priority**| 🟠 High                                                               |
| **Description** | The `GET /` endpoint shows incorrect count for closed issues. When issues are deleted, the count does not update. The counter should only reflect issues currently in the system. |

---

## Issue #9: Add created_by field to issues

| Field       | Value                                                                 |
|-------------|-----------------------------------------------------------------------|
| **Title**   | Add `created_by` field to issues                                      |
| **Label**   | `feature`                                                             |
| **Priority**| 🟢 Low                                                                |
| **Description** | Each issue should have a `created_by` field to track who reported it. For this simple version, accept it as an optional string field in the POST body. Default to "anonymous" if not provided. |

---

## Issue #10: Set up CI/CD pipeline with GitHub Actions

| Field       | Value                                                                 |
|-------------|-----------------------------------------------------------------------|
| **Title**   | Set up CI/CD pipeline with GitHub Actions                             |
| **Label**   | `enhancement`                                                         |
| **Priority**| 🟠 High                                                               |
| **Description** | Create a GitHub Actions workflow file (`.github/workflows/ci.yml`) that automatically runs tests on every push and pull request. This demonstrates automated build and test in the SCM lifecycle. |

**Acceptance Criteria:**
- Workflow triggers on push to `main` and `develop`
- Workflow triggers on pull requests
- Runs `pytest tests/ -v`
- Reports pass/fail status

---

## Summary Table

| #  | Title                                            | Label         | Priority |
|----|--------------------------------------------------|---------------|----------|
| 1  | API returns 500 on empty request body            | bug           | Critical |
| 2  | Add search functionality for issues              | feature       | Medium   |
| 3  | Issue status not updating correctly when reopened | bug           | High     |
| 4  | Add pagination to issue listing                  | enhancement   | Medium   |
| 5  | Write Ansible deployment documentation           | documentation | Low      |
| 6  | API returns 200 for invalid issue ID format      | bug           | Medium   |
| 7  | Add priority-based sorting to issue list         | feature       | Medium   |
| 8  | Closed issues count is incorrect on dashboard    | bug           | High     |
| 9  | Add `created_by` field to issues                 | feature       | Low      |
| 10 | Set up CI/CD pipeline with GitHub Actions        | enhancement   | High     |
