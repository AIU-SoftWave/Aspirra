# 2. Test Cases — Arwa Mohey Hamdy

Owner: `ArwaMohey`. Status/Actual Result are filled from the latest test run (`04-testing-results.md`).

## CareerService

| ID | Requirement | Description | Input | Expected Result | Actual Result | Status |
|---|---|---|---|---|---|---|
| TC-09.1-01 | FR-09.1 | Verify: The system shall allow a student to select a target career from a predefined list. | Valid request | Requirement satisfied | — | Planned |
| TC-09.2-01 | FR-09.2 | Verify: The system shall allow a student to enter a custom target career. | Valid request | Requirement satisfied | — | Planned |
| TC-09.3-01 | FR-09.3 | Verify: The system shall generate a career roadmap with required skills, learning steps, and miles | Valid request | Requirement satisfied | — | Planned |
| TC-09.4-01 | FR-09.4 | Verify: The system shall allow a student to track progress toward completing career roadmap milest | Valid request | Requirement satisfied | — | Planned |
| TC-09.5-01 | FR-09.5 | Verify: The system shall allow a student to update their target career. | Valid request | Requirement satisfied | — | Planned |
| TC-09.6-01 | FR-09.6 | Verify: The system shall regenerate the career roadmap after the target career is updated. | Valid request | Requirement satisfied | — | Planned |

## SkillService

| ID | Requirement | Description | Input | Expected Result | Actual Result | Status |
|---|---|---|---|---|---|---|
| TC-10.1-01 | FR-10.1 | Add skill | With valid input | Saves active skill once | As expected | Passed |
| TC-10.1-02 | FR-10.1 | Add skill | Valid input | Trims name and parses type ignoring case | As expected | Passed |
| TC-10.1-03 | FR-10.1 | Add skill | Uses student id from request | When argument is empty | As expected | Passed |
| TC-10.1-04 | FR-10.1 | Add skill | When duplicate name | Returns duplicate and does not persist | As expected | Passed |
| TC-10.1-05 | FR-10.1 | Add skill | With missing or invalid field | Is rejected before repository | As expected | Passed |
| TC-10.1-06 | FR-10.1 | Get skill | When missing | Returns not found | As expected | Passed |
| TC-10.1-07 | FR-10.1 | Get skill | With empty id | Returns not found without repository call | As expected | Passed |
| TC-10.1-08 | FR-10.1 | Get skill | When exists | Returns skill | As expected | Passed |
| TC-10.1-09 | FR-10.1 | Get skills | Valid input | Returns skills of student | As expected | Passed |
| TC-10.1-10 | FR-10.1 | Get skills | Without student id | Returns empty without repository call | As expected | Passed |
| TC-10.1-11 | FR-10.1 | Health | Valid input | Returns healthy | As expected | Passed |
| TC-10.1-12 | FR-10.1 | Add skill | Valid input | Returns created active skill that can be retrieved | As expected | Passed |
| TC-10.1-13 | FR-10.1 | Add skill | Same name twice | Returns conflict | As expected | Passed |
| TC-10.1-14 | FR-10.1 | Add skill | Missing name | Returns bad request | As expected | Passed |
| TC-10.1-15 | FR-10.1 | Add skill | Invalid level | Returns bad request | As expected | Passed |
| TC-10.1-16 | FR-10.1 | Get skill | When missing | Returns not found | As expected | Passed |
| TC-10.1-17 | FR-10.1 | Get skills | Without student id | Returns bad request | As expected | Passed |
| TC-10.1-18 | FR-10.1 | New skill | Valid input | Starts in new state | As expected | Passed |
| TC-10.1-19 | FR-10.1 | Activate | From new | Becomes active | As expected | Passed |
| TC-10.1-20 | FR-10.1 | Activate | From active | Throws invalid transition | As expected | Passed |
| TC-10.1-21 | FR-10.1 | Add skill | When duplicate | Skill is never activated or saved | As expected | Passed |
| TC-10.1-22 | FR-10.1 | Add skill | When unique | Is saved in active state | As expected | Passed |
| TC-10.2-01 | FR-10.2 | Verify: The system shall compare a student's skills against the required skills of their target ca | Valid request | Requirement satisfied | — | Planned |
| TC-10.3-01 | FR-10.3 | Verify: The system shall identify skill gaps based on career requirements. | Valid request | Requirement satisfied | — | Planned |
| TC-10.4-01 | FR-10.4 | Verify: The system shall allow a student to update skill levels as they progress. | Valid request | Requirement satisfied | — | Planned |

## PortfolioService

| ID | Requirement | Description | Input | Expected Result | Actual Result | Status |
|---|---|---|---|---|---|---|
| TC-11.1-01 | FR-11.1 | Verify: The system shall allow a student to add a project with title, description, technologies, a | Valid request | Requirement satisfied | — | Planned |
| TC-11.2-01 | FR-11.2 | Verify: The system shall allow a student to link projects to the skills they demonstrate. | Valid request | Requirement satisfied | — | Planned |
| TC-11.3-01 | FR-11.3 | Verify: The system shall generate a portfolio view of the student's completed projects. | Valid request | Requirement satisfied | — | Planned |
| TC-11.4-01 | FR-11.4 | Verify: The system shall allow a student to add project links and documentation to their portfolio | Valid request | Requirement satisfied | — | Planned |

## JobPreparationService

| ID | Requirement | Description | Input | Expected Result | Actual Result | Status |
|---|---|---|---|---|---|---|
| TC-12.1-01 | FR-12.1 | Verify: The system shall allow a student to track internship and job applications with company, po | Valid request | Requirement satisfied | — | Planned |
| TC-12.2-01 | FR-12.2 | Verify: The system shall allow a student to track interview preparation tasks for each application | Valid request | Requirement satisfied | — | Planned |
| TC-12.3-01 | FR-12.3 | Verify: The system shall allow a student to track CV updates related to applications. | Valid request | Requirement satisfied | — | Planned |
| TC-12.4-01 | FR-12.4 | Verify: The system shall allow a student to track portfolio updates related to applications. | Valid request | Requirement satisfied | — | Planned |
| TC-12.5-01 | FR-12.5 | Verify: The system shall allow a student to record the outcome of an application. | Valid request | Requirement satisfied | — | Planned |
| TC-12.6-01 | FR-12.6 | Verify: The system shall allow a student to record feedback received for an application. | Valid request | Requirement satisfied | — | Planned |
