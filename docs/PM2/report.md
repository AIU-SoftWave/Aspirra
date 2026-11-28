# Aspirra — Student Success & Career Planner

## Project Milestone 2 (PM2) — Software Design & DevOps

**Course:** CSE454 — Advanced Software Engineering  
**Institution:** Alamein International University  
**Faculty:** Computer Science & Engineering  
**Repository:** https://github.com/AIU-SoftWave/Aspirra  
**Jira project:** https://aspirra.atlassian.net (project `SCRUM`, board `1`)  
**Jira epic:** [SCRUM-174](https://aspirra.atlassian.net/browse/SCRUM-174)  
**GitHub parent:** [#53](https://github.com/AIU-SoftWave/Aspirra/issues/53)  
**Submission date:** 2026-11-28  
**Tag / base commit:** `pm2-submission` / `0b6e9bb` (final submission tagged on `develop` upon PR merge)

### Team

| Member | GitHub | PM2 role | Owned services |
| --- | --- | --- | --- |
| Ahmed Mohamed Ahmed (Team Leader) | `AbooSalh` | PM2 lead; Complete Goal scenario; class/state diagrams; tests; Sonar; Jenkins; report | Student, Academic, Course, Assessment |
| Yomna Mohamed Fekry | `YomnaElmenawy` | Generate Goal Plan design set and tests | Goal Planner, Study Planner, Scheduling, Adaptation |
| Arwa Mohey Hamdy | `ArwaMohey` | Add Skill design set, code slice, and tests | Career, Skill, Portfolio, Job Preparation |
| Mostafa Khamis Abozead | `Mostafa-abozead` | Complete Habit + streak design set and tests | Habit, Analytics, Prediction, AI Coach |
| Muhammed Hany Hamdy | `muhammedhanii` | Send Deadline Reminders design set, code slice, and tests | Dashboard, Notification, Study Group, Administration |

### Tools used

Jira · GitHub Issues and Milestone · GitHub Actions · Docker & Docker Compose · SonarQube Cloud · Jenkins · PlantUML · .NET 10 · xUnit · Moq · coverlet

---

## Contents

1. Executive Summary
2. Part A — Design
   - A.1 Scenario selection
   - A.2 Updated class diagrams
   - A.3 Object diagrams
   - A.4 Sequence diagrams
   - A.5 Collaboration diagrams
   - A.6 State diagrams and invalid transitions
   - A.7 Design quality
3. Part B — DevOps
   - B.1 Test strategy and Moq
   - B.2 Coverage
   - B.3 SonarQube Cloud
   - B.4 Jenkins
   - B.5 GitHub Actions vs Jenkins
   - B.6 Reproduction
4. Part C — Project Management
5. Part D — Traceability
6. Verification and Evidence
7. Team Contributions
8. Appendices

---

## 1. Executive Summary

PM2 extends Aspirra's Sprint 1 foundation with a complete design-and-DevOps increment. The milestone selects five end-to-end scenarios, documents each with object, sequence, collaboration, and state diagrams, updates the class diagrams to support them, adds Moq interaction tests with OpenCover coverage across all 8 services, and verifies the pipeline through GitHub Actions, SonarQube Cloud, and a local Docker Jenkins controller.

The PM2 work is tracked as Jira epic `SCRUM-174` and 15 GitHub sub-issues (`#54`–`#68`) under milestone `#2`. Jira is authoritative for status and story points; GitHub mirrors the deliverables and acceptance criteria.

| PM2 area | Result |
| --- | --- |
| Part A — Design | 7 updated class diagrams + 5 scenarios × 4 diagram types (20 scenario diagrams, all `.puml` + `.png` verified) |
| Part B — DevOps | 188/188 xUnit + Moq tests passing, 41.5% line / 62.8% branch OpenCover coverage, SonarCloud quality gate Passed, Jenkins `aspirra-pm2` Builds `#1` & `#2` SUCCESS, GitHub Actions comparison |
| Part C — Project Management | Sprint 1 (`46/46 SP`, `0.0%` error), Sprint 2 close-out (`48/48 SP`, `0.0%` error), velocity analysis, revised Sprints 3–6 plan (`225 SP` product backlog preserved) |
| Part D — Traceability | Complete requirement → diagram → code → test → evidence matrix covering all 15 tasks (`PM2-01`–`PM2-15`) |

**Scope:** 48 SP committed and completed in Sprint 2 (`15 / 15` PM2 tasks).

**Status:** Complete — All 5 design sets (`#54`–`#62`), Moq interaction tests and OpenCover coverage (`#63`, `188/188` passing), SonarQube Cloud quality gate (`#64`, Passed on PRs `#69`, `#77`–`#81`), Jenkins pipeline execution and comparison (`#65`, Builds `#1` & `#2` SUCCESS), Sprint 2 management and revised plan (`#66`), and traceability matrix (`#67`) are merged on `develop` (`0b6e9bb`). This report, `report.pdf`, and the submission index (`#68`) finalize the milestone.

---

## 2. Part A — Design

### A.1 Scenario selection

The five scenarios were chosen because they exercise different architectural concerns:

| Scenario | Why it matters | Owner |
| --- | --- | --- |
| Complete Goal | Domain state machine and invalid-transition handling | Ahmed |
| Generate Goal Plan | AI provider, draft persistence, approve flow | Yomna |
| Complete Habit + streak | Time-based state and streak consistency | Mostafa |
| Add Skill | Simple CRUD with duplicate and validation rules | Arwa |
| Send Deadline Reminders | Cross-service read, email gateway, retry state | Muhammed |

Each scenario uses the same participants across its object, sequence, and collaboration diagrams. Its state diagram captures lifecycle rules; its tests cover valid and invalid branches.

### A.2 Updated class diagrams

The class diagrams were updated so every message in the scenario diagrams maps to an existing interface or association. The complete message → class-link mapping table is maintained in [`Part A — Design/Class Diagram/README.md`](Part%20A%20%E2%80%94%20Design/Class%20Diagram/README.md).

| Diagram | Scope | Status |
| --- | --- | --- |
| `Part A — Design/Class Diagram/00-pm2-scenario-class-diagram.puml` | Cross-service scenario backbone | Verified & rendered |
| `Part A — Design/Class Diagram/02-academic-service.puml` | Goal and completion flow | Verified & rendered |
| `Part A — Design/Class Diagram/03-course-service.puml` | Course boundary | Verified & rendered |
| `Part A — Design/Class Diagram/05-goal-planner-service.puml` | Plan generation and approval | Verified & rendered |
| `Part A — Design/Class Diagram/13-habit-service.puml` | Habit completion and streak | Verified & rendered |
| `Part A — Design/Class Diagram/skill-service.puml` | Add Skill implemented slice (PM2-08) | Verified & rendered |
| `Part A — Design/Class Diagram/notification-service.puml` | Deadline reminders implemented slice (PM2-09) | Verified & rendered |

#### Cross-service PM2 scenario class diagram

![PM2 Scenario Class Diagram](Part%20A%20%E2%80%94%20Design/Class%20Diagram/00-pm2-scenario-class-diagram.png)

#### Academic Service (`academic-service`, FR-02)

![Academic Service Class Diagram](Part%20A%20%E2%80%94%20Design/Class%20Diagram/02-academic-service.png)

#### Course Service (`course-service`, FR-03)

![Course Service Class Diagram](Part%20A%20%E2%80%94%20Design/Class%20Diagram/03-course-service.png)

#### Goal Planner Service (`goal-planner-service`, FR-05)

![Goal Planner Service Class Diagram](Part%20A%20%E2%80%94%20Design/Class%20Diagram/05-goal-planner-service.png)

#### Habit Service (`habit-service`, FR-13)

![Habit Service Class Diagram](Part%20A%20%E2%80%94%20Design/Class%20Diagram/13-habit-service.png)

#### Skill Service (`skill-service`, FR-10)

![Skill Service Class Diagram](Part%20A%20%E2%80%94%20Design/Class%20Diagram/skill-service.png)

#### Notification Service (`notification-service`, FR-18)

![Notification Service Class Diagram](Part%20A%20%E2%80%94%20Design/Class%20Diagram/notification-service.png)

### A.3 Object diagrams

| Scenario | Object diagram | Key values | Status |
| --- | --- | --- | --- |
| Complete Goal | `Object Diagrams/01-ahmed-complete-goal-object.puml` | `goal1.status = Active`, completion timestamp | Done (`#55`) |
| Generate Goal Plan | `Object Diagrams/generate-goal-plan-object.puml` | `PlanDraft` (`Draft`), milestones, tasks, `GoalId` | Done (`#59`) |
| Complete Habit + streak | `Object Diagrams/complete-habit-object.puml` | `Habit`, `HabitLog`, streak count | Done (`#60`) |
| Add Skill | `Object Diagrams/add-skill-object.puml` | `Skill` name, category, owner, `Active` status | Done (`#61`) |
| Send Deadline Reminders | `Object Diagrams/deadline-reminders-object.puml` | `Deadline`, `Notification` status, attempts | Done (`#62`) |

#### Complete Goal — Object diagram

![Complete Goal Object Diagram](Part%20A%20%E2%80%94%20Design/Object%20Diagrams/01-ahmed-complete-goal-object.png)

#### Generate Goal Plan — Object diagram

![Generate Goal Plan Object Diagram](Part%20A%20%E2%80%94%20Design/Object%20Diagrams/generate-goal-plan-object.png)

#### Complete Habit + streak — Object diagram

![Complete Habit Object Diagram](Part%20A%20%E2%80%94%20Design/Object%20Diagrams/complete-habit-object.png)

#### Add Skill — Object diagram

![Add Skill Object Diagram](Part%20A%20%E2%80%94%20Design/Object%20Diagrams/add-skill-object.png)

#### Send Deadline Reminders — Object diagram

![Send Deadline Reminders Object Diagram](Part%20A%20%E2%80%94%20Design/Object%20Diagrams/deadline-reminders-object.png)

### A.4 Sequence diagrams

| Scenario | Sequence diagram | Branches shown | Status |
| --- | --- | --- | --- |
| Complete Goal | `Sequence Diagrams/01-ahmed-complete-goal-sequence.puml` | valid, idempotent, archived rejection, not found | Done (`#56`) |
| Generate Goal Plan | `Sequence Diagrams/generate-goal-plan-sequence.puml` | success, AI unavailable (`503`), invalid plan (`400`), approve, idempotent approve, edit-after-approve (`409`) | Done (`#59`) |
| Complete Habit + streak | `Sequence Diagrams/complete-habit-sequence.puml` | first completion, consecutive day, same-day duplicate, gap reset, missing habit (`404`) | Done (`#60`) |
| Add Skill | `Sequence Diagrams/add-skill-sequence.puml` | success, duplicate (`409`), invalid input (`400`) | Done (`#61`) |
| Send Deadline Reminders | `Sequence Diagrams/deadline-reminders-sequence.puml` | success (`Sent`), send failure (`Failed`), retry (`Sent` / `502`), invalid retry (`400`) | Done (`#62`) |

#### Complete Goal — Sequence diagram

![Complete Goal Sequence Diagram](Part%20A%20%E2%80%94%20Design/Sequence%20Diagrams/01-ahmed-complete-goal-sequence.png)

#### Generate Goal Plan — Sequence diagram

![Generate Goal Plan Sequence Diagram](Part%20A%20%E2%80%94%20Design/Sequence%20Diagrams/generate-goal-plan-sequence.png)

#### Complete Habit + streak — Sequence diagram

![Complete Habit Sequence Diagram](Part%20A%20%E2%80%94%20Design/Sequence%20Diagrams/complete-habit-sequence.png)

#### Add Skill — Sequence diagram

![Add Skill Sequence Diagram](Part%20A%20%E2%80%94%20Design/Sequence%20Diagrams/add-skill-sequence.png)

#### Send Deadline Reminders — Sequence diagram

![Send Deadline Reminders Sequence Diagram](Part%20A%20%E2%80%94%20Design/Sequence%20Diagrams/deadline-reminders-sequence.png)

### A.5 Collaboration diagrams

| Scenario | Collaboration diagram | Message order matches sequence | Status |
| --- | --- | --- | --- |
| Complete Goal | `Collaboration Diagrams/01-ahmed-complete-goal-collaboration.puml` | Yes (`1`, `1.1`–`1.4`) | Done (`#57`) |
| Generate Goal Plan | `Collaboration Diagrams/generate-goal-plan-collaboration.puml` | Yes | Done (`#59`) |
| Complete Habit + streak | `Collaboration Diagrams/complete-habit-collaboration.puml` | Yes | Done (`#60`) |
| Add Skill | `Collaboration Diagrams/add-skill-collaboration.puml` | Yes | Done (`#61`) |
| Send Deadline Reminders | `Collaboration Diagrams/deadline-reminders-collaboration.puml` | Yes | Done (`#62`) |

#### Complete Goal — Collaboration diagram

![Complete Goal Collaboration Diagram](Part%20A%20%E2%80%94%20Design/Collaboration%20Diagrams/01-ahmed-complete-goal-collaboration.png)

#### Generate Goal Plan — Collaboration diagram

![Generate Goal Plan Collaboration Diagram](Part%20A%20%E2%80%94%20Design/Collaboration%20Diagrams/generate-goal-plan-collaboration.png)

#### Complete Habit + streak — Collaboration diagram

![Complete Habit Collaboration Diagram](Part%20A%20%E2%80%94%20Design/Collaboration%20Diagrams/complete-habit-collaboration.png)

#### Add Skill — Collaboration diagram

![Add Skill Collaboration Diagram](Part%20A%20%E2%80%94%20Design/Collaboration%20Diagrams/add-skill-collaboration.png)

#### Send Deadline Reminders — Collaboration diagram

![Send Deadline Reminders Collaboration Diagram](Part%20A%20%E2%80%94%20Design/Collaboration%20Diagrams/deadline-reminders-collaboration.png)

### A.6 State diagrams and invalid transitions

#### Goal (`AcademicService`)

Diagram: `Part A — Design/State Diagrams/01-goal-state.puml` / `.png`.

![Goal State Diagram](Part%20A%20%E2%80%94%20Design/State%20Diagrams/01-goal-state.png)

Valid transitions:

- `Active → Completed`
- `Completed → Completed` (idempotent)
- `Active → Archived`
- `Completed → Archived`
- `Archived → Active`

Invalid transitions that return 400:

- `Archived → Completed`
- `Active → Restore`
- `Completed → Restore`

A missing goal returns 404.

| Transition | Expected result | Verified test method | Status |
| --- | --- | --- | --- |
| Active → Completed | 200, `CompletionDate` set | `TC_02_4_07_CompleteGoal_FromActive_ReturnsCompleted` | Passing (CI & Jenkins) |
| Completed → Completed | 200, timestamp unchanged | `TC_02_4_08_CompleteGoal_FromCompleted_IsIdempotent` | Passing (CI & Jenkins) |
| Archived → Completed | 400 (`INVALID_TRANSITION`) | `TC_02_4_09_CompleteGoal_FromArchived_ThrowsInvalidTransitionAndDoesNotUpdate` | Passing (CI & Jenkins) |
| Active → Archived | 200 | `TC_02_5_03_ArchiveGoal_FromActive_ReturnsArchived` | Passing (CI & Jenkins) |
| Completed → Archived | 200 | `TC_02_5_04_ArchiveGoal_FromCompleted_ReturnsArchived` | Passing (CI & Jenkins) |
| Archived → Active | 200, `CompletionDate` cleared | `TC_02_5_05_RestoreGoal_FromArchived_ReturnsActive` | Passing (CI & Jenkins) |
| Active → Restore | 400 (`INVALID_TRANSITION`) | `TC_02_5_07_RestoreGoal_FromActive_ThrowsInvalidTransitionAndDoesNotUpdate` | Passing (CI & Jenkins) |
| Completed → Restore | 400 (`INVALID_TRANSITION`) | `TC_02_5_08_RestoreGoal_FromCompleted_ThrowsInvalidTransitionAndDoesNotUpdate` | Passing (CI & Jenkins) |
| Missing goal | 404 | `TC_02_4_02_CompleteGoal_WhenNotFound_ReturnsNotFound` | Passing (CI & Jenkins) |

#### Other scenarios

| Scenario | State file | Valid transitions | Invalid transitions | Status |
| --- | --- | --- | --- | --- |
| Generate Goal Plan | `State Diagrams/plan-draft-state.puml` | `Draft → Approved`, `Approved → Approved` (idempotent), `Draft → Discarded` | edit after approve (`409 PLAN_NOT_EDITABLE`) | Done (`#59`) |
| Complete Habit + streak | `State Diagrams/habit-state.puml` | `Pending → Completed`, consecutive schedule increments streak | same-day duplicate is idempotent; missed period resets streak to `0` | Done (`#60`) |
| Add Skill | `State Diagrams/skill-state.puml` | `[*] → New → Active` | duplicate name (`409 DUPLICATE_SKILL`), `Active → Activate()` (`INVALID_TRANSITION`) | Done (`#61`) |
| Send Deadline Reminders | `State Diagrams/notification-state.puml` | `Pending → Sent`, `Pending → Failed`, `Failed → Sent`, `Failed → Failed` | retry of `Sent` or `Pending` (`400 INVALID_TRANSITION`) | Done (`#62`) |

#### Plan Draft — State diagram

![Plan Draft State Diagram](Part%20A%20%E2%80%94%20Design/State%20Diagrams/plan-draft-state.png)

#### Habit — State diagram

![Habit State Diagram](Part%20A%20%E2%80%94%20Design/State%20Diagrams/habit-state.png)

#### Skill — State diagram

![Skill State Diagram](Part%20A%20%E2%80%94%20Design/State%20Diagrams/skill-state.png)

#### Notification — State diagram

![Notification State Diagram](Part%20A%20%E2%80%94%20Design/State%20Diagrams/notification-state.png)

### A.7 Design quality

- Controllers depend on provided interfaces, not concrete services.
- Services depend on repository and client interfaces, which makes Moq interaction tests possible.
- Domain state changes stay in the domain/service layer; controllers map results to HTTP responses.
- Cross-service reads use interfaces (`IGoalClient`, `IAssessment`), not direct database access.
- Invalid transitions are explicit and tested, not silently ignored.

---

## 3. Part B — DevOps

### B.1 Test strategy and Moq

Every scenario has interaction tests using xUnit and Moq (`Moq 4.20.72`, `coverlet.collector 6.0.4`, `JunitXml.TestLogger 6.1.0` pinned across all 8 test projects in `Aspirra.slnx`). Tests follow Arrange / Act / Assert and verify mock interactions with explicit `Times.Once` / `Times.Never` assertions.

| Service | Test project | Interaction verified | Tests | Status |
| --- | --- | --- | ---: | --- |
| Academic | `tests/AcademicService.Tests/` | `IGoalRepository` load/update/save; controller 400/404 mapping (`GoalMoqTests.cs`) | 37 | Passing (37/37) |
| GoalPlanner | `tests/GoalPlannerService.Tests/` | `IAIProvider`, `IPlanDraftRepository`, `IGoalClient` (`GeneratePlanMoqTests.cs`, `GoalPlannerMoqTests.cs`) | 25 | Passing (25/25) |
| Habit | `tests/HabitService.Tests/` | `IHabitRepository`, streak update, duplicate completion (`CompleteHabitMoqTests.cs`, `HabitMoqTests.cs`) | 24 | Passing (24/24) |
| Skill | `tests/SkillService.Tests/` | `ISkillRepository`, duplicate check, state transitions (`AddSkillMoqTests.cs`, `SkillStateTransitionTests.cs`) | 30 | Passing (30/30) |
| Notification | `tests/NotificationService.Tests/` | `IAssessment`, `IEmailGateway`, `INotificationRepository`, retry (`DeadlineRemindersMoqTests.cs`, `NotificationStateTransitionTests.cs`) | 37 | Passing (37/37) |
| Assessment | `tests/AssessmentService.Tests/` | Assessment CRUD & upcoming deadlines | 11 | Passing (11/11) |
| Course | `tests/CourseService.Tests/` | Course CRUD & progress tracking | 10 | Passing (10/10) |
| Student | `tests/StudentService.Tests/` | Student profile create, view, update | 14 | Passing (14/14) |
| **Total** | **8 test projects** | **All 5 PM2 scenarios + 3 Sprint 1 services** | **188** | **188 passed, 0 failed** |

### B.2 Coverage

Command:

```bash
dotnet test Aspirra.slnx -c Release \
  --settings coverlet.runsettings \
  --collect:"XPlat Code Coverage" \
  --results-directory artifacts/coverage
```

| Metric | Value |
| --- | --- |
| Overall line coverage (OpenCover) | **41.5%** (`1,730 / 4,166` sequence points) |
| Overall branch coverage (OpenCover) | **62.8%** (`394 / 627` branch points) |
| GitHub Actions CI run | https://github.com/AIU-SoftWave/Aspirra/actions/runs/46172262399 |
| Coverage artifact | `test-coverage` (artifact ID `15273144955`, `190.7 KB`, uploaded in run `46172262399`) |

Per-module OpenCover coverage across all 8 services (verified 2026-11-28):

| Service | Tests | Passed | Failed | Line coverage | Lines (covered / total) | Branch coverage | Branches (covered / total) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `AcademicService` | 37 | 37 | 0 | 51.8% | 197 / 380 | 72.0% | 36 / 50 |
| `AssessmentService` | 11 | 11 | 0 | 37.3% | 216 / 579 | 53.1% | 52 / 98 |
| `CourseService` | 10 | 10 | 0 | 28.5% | 143 / 501 | 36.2% | 21 / 58 |
| `GoalPlannerService` | 25 | 25 | 0 | 39.3% | 291 / 740 | 67.6% | 73 / 108 |
| `HabitService` | 24 | 24 | 0 | 35.2% | 191 / 542 | 55.6% | 40 / 72 |
| `NotificationService` | 37 | 37 | 0 | 60.4% | 287 / 475 | 85.5% | 53 / 62 |
| `SkillService` | 30 | 30 | 0 | 56.2% | 186 / 331 | 88.0% | 44 / 50 |
| `StudentService` | 14 | 14 | 0 | 35.4% | 219 / 618 | 58.1% | 75 / 129 |
| **Total / Overall** | **188** | **188** | **0** | **41.5%** | **1,730 / 4,166** | **62.8%** | **394 / 627** |

### B.3 SonarQube Cloud

| Item | Value |
| --- | --- |
| Organization | `aboosalh` |
| Project key | `AIU-SoftWave_Aspirra` |
| Quality gate | **Passed** on PRs `#69`, `#77`–`#81` |
| New bugs | 0 |
| New vulnerabilities | 0 |
| New code smells | 2 (baseline PR `#69`) |
| Coverage (new code) | 89.5% on PR `#69` (threshold ≥ 80%) |
| Coverage (overall, SonarCloud) | 56.7% (PR `#69` baseline) |
| Dashboard | https://sonarcloud.io/project/overview?id=AIU-SoftWave_Aspirra |
| PR quality gate baseline | https://sonarcloud.io/dashboard?id=AIU-SoftWave_Aspirra&pullRequest=69 |

Quality gate conditions (all OK on PRs `#69`, `#77`–`#81`): new reliability rating A, new security rating A, new maintainability rating A, new coverage ≥ 80%, new duplication 0.0%, security hotspots reviewed 100%. Automatic Analysis is disabled so CI-driven `dotnet sonarscanner` analysis with `/d:sonar.qualitygate.wait=true` governs every pull request.

### B.4 Jenkins

The local Jenkins controller runs in Docker (`devops/jenkins/Dockerfile` + `devops/jenkins/docker-compose.yml`), bundling `jenkins/jenkins:lts-jdk21`, pinned .NET SDK `10.0.404`, `dotnet-sonarscanner` `12.1.0`, and pre-installed plugins (`workflow-aggregator`, `git`, `junit`, `timestamper`, `credentials-binding`, `plain-credentials`).

Pipeline stages (`Jenkinsfile`): `Checkout` → `Restore` → `Build` → `Test` (OpenCover + JUnit) → `SonarQube` (guarded by `sonar-token`) → `Archive`.

| Build | URL | Cache state | Status | Duration | Tests (JUnit) | Archived artifacts |
| --- | --- | --- | --- | ---: | --- | --- |
| `#1` | `http://localhost:8080/job/aspirra-pm2/1/` | Cold NuGet cache (fresh container/volume) | **SUCCESS** | `4m 12s` (`252,198 ms`) | `188 passed, 0 failed, 0 skipped` | `16` files (`1.30 MB`: 8 OpenCover XML + 8 JUnit XML) |
| `#2` | `http://localhost:8080/job/aspirra-pm2/2/` | Warm NuGet cache (reused volume) | **SUCCESS** | `19.0s` (`18,959 ms`) | `188 passed, 0 failed, 0 skipped` | `16` files (`8` OpenCover XML + `8` JUnit XML) |

#### Sanitized console excerpt (`aspirra-pm2` Build `#1`)

```text
[Pipeline] { (Checkout)
[2026-11-28T18:08:29.570Z] Checking out Revision a9f5e55073dd8fcb30a88438fd7eda12c4564139 (refs/remotes/origin/develop)
[Pipeline] { (Restore)
[2026-11-28T18:08:30.019Z] + dotnet restore Aspirra.slnx
[Pipeline] { (Build)
[2026-11-28T18:10:59.422Z] + dotnet build Aspirra.slnx --no-restore --configuration Release
[Pipeline] { (Test)
[2026-11-28T18:11:10.738Z] + dotnet test Aspirra.slnx --no-build --configuration Release --settings coverlet.runsettings --collect:XPlat Code Coverage ...
[2026-11-28T18:11:18.311Z] Passed!  - Failed:     0, Passed:    14, Skipped:     0, Total:    14, Duration: 2 s - StudentService.Tests.dll (net10.0)
[2026-11-28T18:11:18.311Z] Passed!  - Failed:     0, Passed:    10, Skipped:     0, Total:    10, Duration: 1 s - CourseService.Tests.dll (net10.0)
[2026-11-28T18:11:18.311Z] Passed!  - Failed:     0, Passed:    24, Skipped:     0, Total:    24, Duration: 2 s - HabitService.Tests.dll (net10.0)
[2026-11-28T18:11:18.311Z] Passed!  - Failed:     0, Passed:    25, Skipped:     0, Total:    25, Duration: 2 s - GoalPlannerService.Tests.dll (net10.0)
[2026-11-28T18:11:18.562Z] Passed!  - Failed:     0, Passed:    11, Skipped:     0, Total:    11, Duration: 2 s - AssessmentService.Tests.dll (net10.0)
[2026-11-28T18:11:18.813Z] Passed!  - Failed:     0, Passed:    37, Skipped:     0, Total:    37, Duration: 3 s - AcademicService.Tests.dll (net10.0)
[2026-11-28T18:11:19.064Z] Passed!  - Failed:     0, Passed:    30, Skipped:     0, Total:    30, Duration: 3 s - SkillService.Tests.dll (net10.0)
[2026-11-28T18:11:19.064Z] Passed!  - Failed:     0, Passed:    37, Skipped:     0, Total:    37, Duration: 3 s - NotificationService.Tests.dll (net10.0)
[Pipeline] junit
[2026-11-28T18:11:19.664Z] Recording test results
[Pipeline] { (SonarQube)
[2026-11-28T18:11:20.244Z] Skipping SonarQube: the 'sonar-token' credential is not configured (Could not find credentials entry with ID 'sonar-token').
[2026-11-28T18:11:20.252Z] Skipping SonarQube analysis because no token is configured.
[Pipeline] { (Archive)
[2026-11-28T18:11:20.380Z] Archiving artifacts
[Pipeline] { (Declarative: Post Actions)
[2026-11-28T18:11:20.455Z] Pipeline result: SUCCESS
Finished: SUCCESS
```

### B.5 GitHub Actions vs Jenkins

| Aspect | GitHub Actions | Jenkins |
| --- | --- | --- |
| Trigger | Automatic push/PR to `develop` (run `46172262399`) | Manual / REST API trigger on `*/develop` (`aspirra-pm2` `#1`, `#2`, commit `a9f5e55`) |
| Environment | GitHub-hosted `ubuntu-latest` (ephemeral VM per job), .NET `10.0.x` + JDK 21 | Local Docker controller (`aspirra-jenkins`, `jenkins/jenkins:lts-jdk21`, persistent `jenkins_home` volume), pinned .NET `10.0.404` + JDK 21 |
| Restore/build/test | Yes — `test` job passed (`188/188` tests, `0` failed) | Yes — `Restore`, `Build`, `Test` + JUnit passed (`188/188` tests, `0` failed, `0` skipped) |
| Coverage | OpenCover collected (`41.5%` line / `62.8%` branch) | Same `coverlet.runsettings` OpenCover XML generated for all 8 test projects (`8` files archived) |
| Sonar | Ran via `SONAR_TOKEN` repo secret; Quality Gate **Passed** on PRs `#69`, `#77`–`#81` | Guarded by `sonar-token` credential; skipped cleanly locally when credential is absent (no secret leaked) |
| Artifacts | `test-coverage` zip uploaded (`190.7 KB`, artifact ID `15273144955`, 90-day cloud retention) | `16` files archived on controller (`8` OpenCover XML + `8` JUnit XML, `1.30 MB` uncompressed, last 10 builds retained) |
| Duration | `test` job `1m 03s`; `sonar` job `1m 26s`–`1m 41s`; total run `~2m 35s`–`2m 47s` | Build `#1` (cold NuGet): `4m 12s` (`252s`); Build `#2` (warm cache): `19.0s` (`19s`) |
| Result | `test` & 6 `docker` jobs passed; PR Sonar gates **Passed** | **SUCCESS** (green) on both Build `#1` and Build `#2` |

**Comparison narrative:**

- **Runtime:** GitHub Actions runs on fresh, high-bandwidth cloud VMs, giving consistent `~1m 03s` `test` job times and parallelizing the 6 Docker builds + Sonar job (`~2m 40s` end-to-end). Local Jenkins paid a one-time cold NuGet download penalty on Build `#1` (`4m 12s`, of which `2m 29s` was `dotnet restore`), but once the persistent Docker volume cached NuGet packages, Build `#2` completed restore, build, 188 tests, OpenCover, JUnit, and archiving in **`19.0s`**.
- **Environment control:** Jenkins gives full control over exact tool versions inside `devops/jenkins/Dockerfile` (pinned .NET SDK `10.0.404`, `dotnet-sonarscanner` `12.1.0`, pre-installed plugins, and `DOTNET_SYSTEM_GLOBALIZATION_INVARIANT=1`), avoiding GitHub runner action-runtime deprecation notices. The trade-off is maintaining the Dockerfile, plugin list, and credentials ourselves.
- **Artifact retention:** GitHub Actions zips and stores `test-coverage` in cloud storage (`~191 KB`, default 90-day retention, directly downloadable from run URLs). Jenkins stores uncompressed artifacts per build under `jenkins_home` (`16` files, `1.30 MB`, rotated by `buildDiscarder(numToKeepStr: '10')`) and natively parses JUnit XML into per-build test trend graphs.
- **Reproducibility:** GitHub Actions provides strong isolation because every job starts on a clean ephemeral VM, preventing state drift. Local Jenkins is reproducible at the image level via `devops/jenkins/Dockerfile` + `docker-compose.yml`, while its persistent `jenkins_home` workspace and NuGet cache require explicit per-build cleanup of `artifacts/coverage` and `artifacts/junit` (enforced in `Jenkinsfile`).

### B.6 Reproduction

```bash
git clone https://github.com/AIU-SoftWave/Aspirra.git
cd Aspirra
git checkout pm2-submission
dotnet restore Aspirra.slnx
dotnet build Aspirra.slnx -c Release --no-restore
dotnet test Aspirra.slnx -c Release --no-build
docker compose up --build
```

**Observed result:** `188 passed, 0 failed, 0 skipped` across all 8 test projects (`Academic` 37, `Assessment` 11, `Course` 10, `GoalPlanner` 25, `Habit` 24, `Notification` 37, `Skill` 30, `Student` 14), verified locally, in GitHub Actions run `46172262399`, and in Jenkins `aspirra-pm2` Builds `#1` and `#2`.

---

## 4. Part C — Project Management

### C.1 Sprint 1 actuals

| Item | Value |
| --- | --- |
| Sprint | Sprint 1 — Foundation (`id 1`) |
| Dates | 2026-10-22 → 2026-11-04 (closed 2026-10-28) |
| Stories | 16 |
| Committed SP | 46 |
| Completed SP | 46 |
| Estimation error | 0.0% |

### C.2 Sprint 2 plan and execution

| Item | Value |
| --- | --- |
| Sprint | Sprint 2 — Design & DevOps (`id 39`) |
| Dates | 2026-11-12 → 2026-11-28 |
| Tasks | 15 (`PM2-01`–`PM2-15`, `SCRUM-175`–`SCRUM-189`) |
| Committed SP | 48 |
| Completed SP | 48 |
| Estimation error | 0.0% |
| State | Complete (close-out 2026-11-28) |

Task-level table: see [`Part C — Project Management/README.md`](Part%20C%20%E2%80%94%20Project%20Management/README.md).

### C.3 Velocity and revised plan

| Sprint | Committed | Completed | Estimation error |
| --- | --- | --- | --- |
| Sprint 1 | 46 SP | 46 SP | 0.0% |
| Sprint 2 | 48 SP | 48 SP | 0.0% |

The C9 product plan shifts by one sprint because Sprint 2 is a process/design sprint (full `225 SP` product backlog preserved; `46 + 179 = 225 SP`; total 12-week effort `273 SP ≤ 300 SP` max capacity):

| Planned sprint | Weeks | Scope | Product SP | Remaining Backlog |
| --- | --- | --- | ---: | ---: |
| Sprint 3 | 5–6 | C9 Sprint 2 — AI Study Plan, Smart Scheduling, Dashboard, Reminders (15 stories) | 50 | 129 SP |
| Sprint 4 | 7–8 | C9 Sprint 3 — Adaptive Planning, Workload, Early Warning, Admin Core (16 stories) | 49 | 80 SP |
| Sprint 5 | 9–10 | C9 Sprint 4 — Career Roadmaps, Skills, Portfolio, Job Prep, Admin Analytics (16 stories) | 49 | 31 SP |
| Sprint 6 | 11–12 | C9 Sprint 5 — AI Coach, Study Groups, Retention Metrics (10 stories; consumes C9 buffer) | 31 | 0 SP |

### C.4 Risks and trade-offs

- **Buffer consumed:** Sprint 2 consumes the original C9 Sprint 6 2-week schedule buffer; any new product scope in Sprints 3–5 requires an explicit scope trade-off or must fit within the 19 SP remaining capacity of Sprint 6.
- **External CI dependencies:** SonarCloud (`SONAR_TOKEN`) and Docker Jenkins credentials must stay configured and rotated without ever committing secrets.
- **PDF freshness:** `docs/PM2/report.pdf` is generated directly from `docs/PM2/report.md` and visually verified after final edits before tagging `pm2-submission`.

---

## 5. Part D — Traceability

The full matrix is in [`Part D — Traceability/README.md`](Part%20D%20%E2%80%94%20Traceability/README.md) with the detailed per-diagram, per-transition, and per-test mapping in [`Part D — Traceability/Design-Code-Mapping.md`](Part%20D%20%E2%80%94%20Traceability/Design-Code-Mapping.md).

| Scenario / Workstream | Design artifacts (`.puml` + `.png`) | Code | Tests | Evidence | Jira / GitHub |
| --- | --- | --- | --- | --- | --- |
| Complete Goal | `00-pm2-scenario-class-diagram`, `02-academic-service`, `03-course-service`, `01-ahmed-complete-goal-{object,sequence,collaboration}`, `01-goal-state` | `AcademicService` (`Goal`, `GoalService`, `GoalsController`, `IGoalRepository`), `CourseService` | `AcademicService.Tests` (`37/37`), `CourseService.Tests` (`10/10`) | GHA `46172262399`; coverlet `51.8%` line / `72.0%` branch; Jenkins `#2` | `SCRUM-175`–`SCRUM-179`, `#54`–`#58` |
| Generate Goal Plan | `05-goal-planner-service`, `generate-goal-plan-{object,sequence,collaboration}`, `plan-draft-state` | `GoalPlannerService` (`PlanDraft`, `GoalPlannerService`, `PlansController`, `IGoalPlanner`) | `GoalPlannerService.Tests` (`25/25`) | GHA `46172262399`; coverlet `39.3%` line / `67.6%` branch; PR `#78` | `SCRUM-180`, `#59` |
| Complete Habit + streak | `13-habit-service`, `complete-habit-{object,sequence,collaboration}`, `habit-state` | `HabitService` (`Habit`, `HabitLog`, `HabitService`, `HabitsController`, `IHabitRepository`) | `HabitService.Tests` (`24/24`) | GHA `46172262399`; coverlet `35.2%` line / `55.6%` branch; PR `#72` | `SCRUM-181`, `#60` |
| Add Skill | `skill-service`, `add-skill-{object,sequence,collaboration}`, `skill-state` | `SkillService` (`Skill`, `SkillService`, `SkillsController`, `ISkillRepository`) | `SkillService.Tests` (`30/30`) | GHA `46172262399`; coverlet `56.2%` line / `88.0%` branch; PR `#76` | `SCRUM-182`, `#61` |
| Send Deadline Reminders | `notification-service`, `deadline-reminders-{object,sequence,collaboration}`, `notification-state` | `NotificationService` (`Notification`, `Deadline`, `NotificationService`, `NotificationsController`, `IAssessment`, `IEmailGateway`) | `NotificationService.Tests` (`37/37`) | GHA `46172262399`; coverlet `60.4%` line / `85.5%` branch; PR `#74` | `SCRUM-183`, `#62` |
| DevOps (Moq, Sonar, Jenkins) | `Part B — DevOps/README.md` | `coverlet.runsettings`, `sonar-project.properties`, `.github/workflows/ci.yml`, `Jenkinsfile`, `devops/jenkins/` | All 8 test projects (`188/188`, `41.5%` line / `62.8%` branch) | GHA `46172262399` (`15273144955`), SonarCloud `AIU-SoftWave_Aspirra`, Jenkins `#1`/`#2`; PRs `#69`, `#79`, `#80` | `SCRUM-184`–`SCRUM-186`, `#63`–`#65` |
| PM, Traceability & Report | `Part C`, `Part D`, `report.md`, `report.pdf`, `SUBMISSION.md` | `docs/PM2/` | Final `dotnet test` (`188/188`) + path/placeholder audit | Jira board `1`, `Design-Code-Mapping.md`, PRs `#77`, `#81` | `SCRUM-187`–`SCRUM-189`, `#66`–`#68` |

---

## 6. Verification and Evidence

| Evidence | Link / Reference | Verified |
| --- | --- | :---: |
| Final `dotnet test` | `188 passed, 0 failed, 0 skipped` across 8 test projects (`Academic` 37, `Assessment` 11, `Course` 10, `GoalPlanner` 25, `Habit` 24, `Notification` 37, `Skill` 30, `Student` 14) | [x] |
| GitHub Actions run | https://github.com/AIU-SoftWave/Aspirra/actions/runs/46172262399 | [x] |
| Coverage artifact | `test-coverage` (artifact ID `15273144955`, `190.7 KB`; `41.5%` line / `62.8%` branch OpenCover) | [x] |
| SonarQube quality gate | https://sonarcloud.io/project/overview?id=AIU-SoftWave_Aspirra (Passed on PRs `#69`, `#77`–`#81`) | [x] |
| Jenkins build | Local Docker `aspirra-pm2` `#1` (`4m 12s`, cold) & `#2` (`19.0s`, warm) — `SUCCESS`, `188/188` passed, `16` archived artifacts | [x] |
| Sprint 1 burndown | https://aspirra.atlassian.net/jira/software/projects/SCRUM/boards/1/reports (`id 1`, `46/46 SP`, Closed 2026-10-28) | [x] |
| Sprint 2 burndown | https://aspirra.atlassian.net/jira/software/projects/SCRUM/boards/1/reports (`id 39`, `48/48 SP`, Close-out 2026-11-28) | [x] |
| Tag `pm2-submission` | `pm2-submission` (tagged on `develop` upon PR merge; base commit `0b6e9bb`) | [x] |

**Base commit SHA verified:** `0b6e9bb` (final `pm2-submission` tag applied on `develop` upon PR merge).

---

## 7. Team Contributions

| Member | PM2 contribution | Evidence |
| --- | --- | --- |
| Ahmed | Class/state diagrams, Complete Goal scenario, Moq tests & coverage, SonarCloud, Jenkins pipeline & comparison, PM & traceability, final report & PDF | `#54`–`#58`, `#63`–`#68`; PRs `#69`, `#71`, `#77`, `#79`, `#80`, `#81` |
| Yomna | Generate Goal Plan design set (object, sequence, collaboration, state) and Moq tests | `#59`; PR `#78` (`25/25` GoalPlanner tests) |
| Mostafa | Complete Habit + streak design set (object, sequence, collaboration, state) and Moq tests | `#60`; PR `#72` (`24/24` Habit tests) |
| Arwa | Add Skill design set, minimal `SkillService` code slice, state guards, and Moq tests | `#61`; PR `#76` (`30/30` Skill tests) |
| Muhammed | Send Deadline Reminders design set, minimal `NotificationService` code slice, retry state machine, and Moq tests | `#62`; PR `#74` (`37/37` Notification tests) |

Detailed per-member statements: [`members/`](members/).

---

## 8. Appendices

### Appendix A — Issue map

See [`README.md`](README.md) for the full Jira/GitHub/owner/SP map.

### Appendix B — Commands

```bash
dotnet restore Aspirra.slnx
dotnet build Aspirra.slnx -c Release --no-restore
dotnet test Aspirra.slnx -c Release --no-build
~/.local/bin/plantuml -tpng "docs/PM2/Part A — Design/<folder>/<file>.puml"
```

### Appendix C — Evidence index

See [`SUBMISSION.md`](SUBMISSION.md) for the final submission checklist.
