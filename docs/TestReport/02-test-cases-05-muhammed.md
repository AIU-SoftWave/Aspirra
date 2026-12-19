# 2. Test Cases — Muhammed Hany Hamdy

Owner: `muhammedhanii`. Status/Actual Result are filled from the latest test run (`04-testing-results.md`).

## DashboardService

| ID | Requirement | Description | Input | Expected Result | Actual Result | Status |
|---|---|---|---|---|---|---|
| TC-17.1-01 | FR-17.1 | Verify: The system shall display today's tasks and upcoming deadlines on the student dashboard. | Valid request | Requirement satisfied | — | Planned |
| TC-17.2-01 | FR-17.2 | Verify: The system shall display the current status of each goal on the dashboard. | Valid request | Requirement satisfied | — | Planned |
| TC-17.3-01 | FR-17.3 | Verify: The system shall display the completion percentage of each goal on the dashboard. | Valid request | Requirement satisfied | — | Planned |
| TC-17.4-01 | FR-17.4 | Verify: The system shall display habit streaks and completion status on the dashboard. | Valid request | Requirement satisfied | — | Planned |
| TC-17.5-01 | FR-17.5 | Verify: The system shall display the study workload summary of each active goal on the dashboard. | Valid request | Requirement satisfied | — | Planned |
| TC-17.6-01 | FR-17.6 | Verify: The system shall display career progress on the dashboard. | Valid request | Requirement satisfied | — | Planned |

## NotificationService

| ID | Requirement | Description | Input | Expected Result | Actual Result | Status |
|---|---|---|---|---|---|---|
| TC-18.1-01 | FR-18.1 | Send reminders | When email succeeds | Saves sent notification | As expected | Passed |
| TC-18.1-02 | FR-18.1 | Send reminders | When email fails | Saves failed notification | As expected | Passed |
| TC-18.1-03 | FR-18.1 | Send reminders | With completed deadline | Sends nothing | As expected | Passed |
| TC-18.1-04 | FR-18.1 | Send reminders | With no deadlines | Does not save | As expected | Passed |
| TC-18.1-05 | FR-18.1 | Send reminders | With two deadlines | Sends two emails and saves once | As expected | Passed |
| TC-18.1-06 | FR-18.1 | Send reminders | With invalid input | Is rejected before any call | As expected | Passed |
| TC-18.1-07 | FR-18.1 | Retry | From failed | Sends and marks sent | As expected | Passed |
| TC-18.1-08 | FR-18.1 | Retry | When email fails again | Stays failed and returns send failed | As expected | Passed |
| TC-18.1-09 | FR-18.1 | Retry | When not failed | Is rejected without sending | As expected | Passed |
| TC-18.1-10 | FR-18.1 | Retry | When missing | Returns not found | As expected | Passed |
| TC-18.1-11 | FR-18.1 | Get notification | When exists | Returns it | As expected | Passed |
| TC-18.1-12 | FR-18.1 | Get notification | With empty id | Returns not found without repository call | As expected | Passed |
| TC-18.1-13 | FR-18.1 | Get deadlines | Valid input | Returns assignments and exams inside the window | As expected | Passed |
| TC-18.1-14 | FR-18.1 | Get deadlines | When service returns error | Returns empty | As expected | Passed |
| TC-18.1-15 | FR-18.1 | Get deadlines | When service is down | Returns empty | As expected | Passed |
| TC-18.1-16 | FR-18.1 | To deadlines | With null summary | Returns empty | As expected | Passed |
| TC-18.1-17 | FR-18.1 | Health | Valid input | Returns healthy | As expected | Passed |
| TC-18.1-18 | FR-18.1 | Send deadline reminders | Valid input | Returns sent notification that can be retrieved | As expected | Passed |
| TC-18.1-19 | FR-18.1 | Failed reminder | Can be retried once | Then retry is rejected | As expected | Passed |
| TC-18.1-20 | FR-18.1 | Retry | When email fails again | Returns bad gateway | As expected | Passed |
| TC-18.1-21 | FR-18.1 | Retry | When missing | Returns not found | As expected | Passed |
| TC-18.1-22 | FR-18.1 | Get notification | When missing | Returns not found | As expected | Passed |
| TC-18.1-23 | FR-18.1 | Send deadline reminders | Without email | Returns bad request | As expected | Passed |
| TC-18.1-24 | FR-18.1 | New notification | Valid input | Starts pending | As expected | Passed |
| TC-18.1-25 | FR-18.1 | Mark sent | From pending | Becomes sent | As expected | Passed |
| TC-18.1-26 | FR-18.1 | Mark failed | From pending | Becomes failed | As expected | Passed |
| TC-18.1-27 | FR-18.1 | Mark sent | From failed | Retry becomes sent | As expected | Passed |
| TC-18.1-28 | FR-18.1 | Mark failed | From failed | Retry fails again and stays failed | As expected | Passed |
| TC-18.1-29 | FR-18.1 | Mark sent | From sent | Throws invalid transition | As expected | Passed |
| TC-18.1-30 | FR-18.1 | Mark failed | From sent | Throws invalid transition | As expected | Passed |
| TC-18.1-31 | FR-18.1 | Can retry | When not failed | Is false | As expected | Passed |
| TC-18.2-01 | FR-18.2 | Verify: The system shall send reminders for scheduled study tasks. | Valid request | Requirement satisfied | — | Planned |
| TC-18.3-01 | FR-18.3 | Verify: The system shall send reminders for scheduled habits. | Valid request | Requirement satisfied | — | Planned |
| TC-18.4-01 | FR-18.4 | Verify: The system shall send early warning notifications when a student is at risk of missing dea | Valid request | Requirement satisfied | — | Planned |
| TC-18.5-01 | FR-18.5 | Verify: The system shall send goal milestone reminders. | Valid request | Requirement satisfied | — | Planned |
| TC-18.6-01 | FR-18.6 | Verify: The system shall notify a student when a habit streak reaches a new milestone. | Valid request | Requirement satisfied | — | Planned |

## StudyGroupService

| ID | Requirement | Description | Input | Expected Result | Actual Result | Status |
|---|---|---|---|---|---|---|
| TC-19.1-01 | FR-19.1 | Verify: The system shall allow a student to create a study group. | Valid request | Requirement satisfied | — | Planned |
| TC-19.2-01 | FR-19.2 | Verify: The system shall allow a student to join a study group. | Valid request | Requirement satisfied | — | Planned |
| TC-19.3-01 | FR-19.3 | Verify: The system shall allow study group members to share goals. | Valid request | Requirement satisfied | — | Planned |
| TC-19.4-01 | FR-19.4 | Verify: The system shall allow study group members to track group progress. | Valid request | Requirement satisfied | — | Planned |
| TC-19.5-01 | FR-19.5 | Verify: The system shall allow a student to find an accountability partner. | Valid request | Requirement satisfied | — | Planned |
| TC-19.6-01 | FR-19.6 | Verify: The system shall allow a student to connect with an accountability partner. | Valid request | Requirement satisfied | — | Planned |
| TC-19.7-01 | FR-19.7 | Verify: The system shall allow study groups to share progress updates. | Valid request | Requirement satisfied | — | Planned |
| TC-19.8-01 | FR-19.8 | Verify: The system shall allow study groups to share support messages. | Valid request | Requirement satisfied | — | Planned |

## AdministrationService

| ID | Requirement | Description | Input | Expected Result | Actual Result | Status |
|---|---|---|---|---|---|---|
| TC-20.1-01 | FR-20.1 | Verify: The system shall allow an administrator to view student account details. | Valid request | Requirement satisfied | — | Planned |
| TC-20.2-01 | FR-20.2 | Verify: The system shall allow an administrator to create a student account. | Valid request | Requirement satisfied | — | Planned |
| TC-20.3-01 | FR-20.3 | Verify: The system shall allow an administrator to update student account details. | Valid request | Requirement satisfied | — | Planned |
| TC-20.4-01 | FR-20.4 | Verify: The system shall allow an administrator to suspend a student account. | Valid request | Requirement satisfied | — | Planned |
| TC-20.5-01 | FR-20.5 | Verify: The system shall provide usage statistics showing the number of registered students. | Valid request | Requirement satisfied | — | Planned |
| TC-20.6-01 | FR-20.6 | Verify: The system shall provide usage statistics showing the number of active students. | Valid request | Requirement satisfied | — | Planned |
| TC-20.7-01 | FR-20.7 | Verify: The system shall provide usage statistics showing platform feature usage. | Valid request | Requirement satisfied | — | Planned |
| TC-20.8-01 | FR-20.8 | Verify: The system shall allow an administrator to investigate student account issues. | Valid request | Requirement satisfied | — | Planned |
| TC-20.9-01 | FR-20.9 | Verify: The system shall allow an administrator to resolve student account issues. | Valid request | Requirement satisfied | — | Planned |
| TC-20.10-01 | FR-20.10 | Verify: The system shall display platform retention metrics showing student activity over time. | Valid request | Requirement satisfied | — | Planned |
