# OrangeHRM Test Case Checklist

Structured test cases by module for OrangeHRM. Use this as a checklist and track automation status in the RTM below.

---

## 1. Authentication (Login / Session)

| Area | Test case | Automated |
|------|-----------|-----------|
| Valid login | Valid username/password → dashboard; URL and page title correct | Y |
| Invalid login (wrong password) | Wrong password → error message, no dashboard | Y |
| Invalid login (wrong username) | Wrong username → error message | Y |
| Validation | Empty username → validation or error | Y |
| Validation | Empty password → validation or error | Y |
| Security / UX | Password field is masked | N |
| Logout | Logout → redirect to login; session invalidated | Y |
| Session | Session timeout or re-login after idle | N |

## 2. Admin Module

| Area | Test case | Automated |
|------|-----------|-----------|
| Organization | View/edit organization name, tax ID; save and verify | N |
| Locations | Add/edit/delete location; list shows changes | N |
| Job titles | Add/edit/delete job title; appears in PIM dropdown | N |
| Pay grades | Add/edit/delete pay grade | N |
| Employment status | Add/edit/delete employment status | N |
| Job categories | Add/edit/delete job category | N |
| Work shifts | Add/edit/delete work shift and times | N |
| Qualifications – Education | Add/edit/delete education level | N |
| Qualifications – Skills | Add/edit/delete skill | N |
| Qualifications – Languages | Add/edit/delete language and fluency | N |
| Qualifications – Licenses | Add/edit/delete license | N |
| User management | Add user (username, role Admin/ESS, employee link) | N |
| User management | Edit user; delete user | N |
| User management | Search by username/role; validation (required, duplicate) | N |
| Optional fields | Configure PIM optional fields; verify in add employee | N |

## 3. PIM (Personnel Information Management)

| Area | Test case | Automated |
|------|-----------|-----------|
| Employee list | List loads; columns (ID, name, job title, department) | Y |
| Add employee | Add with required fields only | Y |
| Add employee | Add with main fields; employee ID (auto/manual) | Y |
| Search | Search by name, ID, job title, employment status | Y |
| Search | Clear search; no results message | N |
| Edit employee | Edit personal details, job; save; changes visible | Y |
| Delete employee | Delete employee; confirm; removed from list | Y |
| Reports | Run report (e.g. by department); expected columns/data | N |

## 4. Leave Module

| Area | Test case | Automated |
|------|-----------|-----------|
| Leave list | View leave list; filters (date range, status, employee) | Y |
| Apply leave | Apply full day leave (single day); within entitlement | Y |
| Apply leave | Apply leave with comment | Y |
| Validation | Overlapping leave rejected or warned | N |
| Approve/Reject | Approve leave → status and balance updated | N |
| Entitlements | Add leave entitlement for employee | N |
| Holidays | Add/edit/delete holiday | N |

## 5. Recruitment

| Area | Test case | Automated |
|------|-----------|-----------|
| Vacancies | Add job vacancy; edit; close; list and search | N |
| Candidates | Add candidate to vacancy; upload attachment | N |
| Workflow | Shortlist; reject; schedule interview; offer job | N |
| Search | Search candidates by vacancy, status, name | N |

## 6. Time Module

| Area | Test case | Automated |
|------|-----------|-----------|
| Timesheets | Create/edit/submit timesheet; approve | N |
| Attendance | Punch in/out; edit attendance | N |
| Projects | Add/edit project; assign employees | N |

## 7. Cross-cutting and UI

| Area | Test case | Automated |
|------|-----------|-----------|
| Navigation | Main menu items open correct page (Admin, PIM, Leave, etc.) | Y |
| Role-based | ESS user sees restricted menu; Admin sees full access | N |
| Breadcrumbs | Page title and breadcrumb match section | N |

---

## Requirements Traceability Matrix (RTM)

| ID | Module | Scenario | Automated |
|----|--------|----------|-----------|
| AUTH-01 | Authentication | Valid login redirects to dashboard | Y |
| AUTH-02 | Authentication | Invalid credentials show error | Y |
| AUTH-03 | Authentication | Empty username/password validation | Y |
| AUTH-04 | Authentication | Logout redirects to login | Y |
| PIM-01 | PIM | Employee list loads with columns | Y |
| PIM-02 | PIM | Add employee with required fields | Y |
| PIM-03 | PIM | Add employee with full details | Y |
| PIM-04 | PIM | Search employees by name/ID | Y |
| PIM-05 | PIM | Edit employee and verify changes | Y |
| PIM-06 | PIM | Delete employee and confirm removal | Y |
| LEAVE-01 | Leave | Leave list and filters work | Y |
| LEAVE-02 | Leave | Apply single-day leave | Y |
| LEAVE-03 | Leave | Apply leave with comment | Y |
| NAV-01 | UI | Navigation to main modules works | Y |

Update the "Automated" column as you add tests.
