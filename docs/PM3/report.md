# Aspirra — Student Success & Career Planner

## Project Milestone 3 (PM3) — Software Design & DevOps Final Report

**Course:** CSE454 — Advanced Software Engineering  
**Institution:** Alamein International University  
**Faculty:** Computer Science & Engineering  
**Repository:** https://github.com/AIU-SoftWave/Aspirra  
**Jira project:** https://aspirra.atlassian.net (`SCRUM`, board `1`, Sprint `72`)  
**Jira epic:** [SCRUM-190](https://aspirra.atlassian.net/browse/SCRUM-190) (`33 SP`, 9 tasks)  
**GitHub parent:** [#93](https://github.com/AIU-SoftWave/Aspirra/issues/93)  
**Snapshot date:** 15 December 2026 (milestone due 18 December 2026)  
**Branch:** `feature/92-pm3-08-report-pdf` (integrating `#84`–`#91` from `feature/pm3-design-devops` at `f8cc4df`)

### Team

| Member | GitHub | PM3 Role | Owned Services |
| --- | --- | --- | --- |
| Ahmed Mohamed Ahmed (Team Leader) | `AbooSalh` | `PM3-04` Kubernetes/Minikube, `PM3-06` AWS EC2 pipeline, `PM3-08` Final Report & PDF | Student, Academic, Course, Assessment |
| Yomna Mohamed Fekry | `YomnaElmenawy` | `PM3-01` Activity diagram, `PM3-02` Container & Component diagrams | Goal Planner, Study Planner, Scheduling, Adaptation |
| Arwa Mohey Hamdy | `ArwaMohey` | `PM3-07` Sprint metrics, burndown & estimation error charts | Career, Skill, Portfolio, Job Preparation |
| Mostafa Khamis Abozead | `Mostafa-abozead` | `PM3-05` Prometheus & Grafana dashboard and `AspirraServiceDown` alert | Habit, Analytics, Prediction, AI Coach |
| Muhammed Hany Hamdy | `muhammedhanii` | `PM3-03` Deployment diagram, `PM3-09` Design → Code traceability matrix | Dashboard, Notification, Study Group, Administration |

### Tools Used

Jira · GitHub Issues & Actions · Docker & Docker Compose v2 · Kubernetes & Minikube (`v1.39.0` / K8s `v1.37.0`) · Prometheus (`v2.55.1`) · Blackbox Exporter (`v0.25.0`) · Grafana (`11.3.1`) · AWS CLI & EC2 · Jenkins · SonarQube Cloud · PlantUML (`1.2026.10`) · .NET 10 · xUnit · Moq · Coverlet · Python / Matplotlib

---

## Contents

1. Executive Summary
2. Part A — Design
   - A.1 Activity Diagram (Main Business Flow)
   - A.2 Updated UML 2.x Container Diagrams
   - A.3 Updated UML 2.x Component Diagrams
   - A.4 UML 2.x Deployment Diagram
   - A.5 Carried-Over PM2 Behavioral & Class Diagrams
3. Part B — DevOps
   - B.1 Kubernetes Manifests & Minikube Operations
   - B.2 Prometheus & Grafana Monitoring and Alerting
   - B.3 AWS EC2 Automated Deployment with Manual Approval
   - B.4 Test Suite & CI/CD Baseline
4. Part C — Project Management
   - C.1 Sprint 1–3 Plan & Jira Sprint 3 Snapshot
   - C.2 Sprint Burndown Charts (Sprints 1–3)
   - C.3 Whole-Project Estimation Error Over Time
5. Part D — Traceability
   - D.1 Master PM3 Deliverable Matrix (`PM3-01`–`PM3-09`)
   - D.2 Activity, Container, Component, Deployment & PM2 Traceability
   - D.3 Matrix Verification Results
6. Verification Summary & Honest Status

---

## 1. Executive Summary

Project Milestone 3 (PM3) completes Aspirra's architecture synchronization, container orchestration, live observability, automated cloud deployment pipeline, sprint analytics, and end-to-end traceability ahead of the final PM4 release (`v1.0.0`). All nine PM3 tasks (`PM3-01`–`PM3-09`, GitHub `#84`–`#92`, Jira `SCRUM-192`–`SCRUM-200`) integrate cleanly while preserving the 20-service modular architecture and `190/190` passing unit, API, and Moq interaction tests.

| PM3 Area | Key Result |
| --- | --- |
| **Part A — Design** | End-to-end Activity diagram (`PM3-01`), updated UML 2.x Container (`1` full + `6` split) and `20` Component diagrams (`PM3-02`, zero `C4_*` macros, `36` dependencies preserved), Deployment diagram (`PM3-03`) mapped 1:1 to `k8s/` & AWS EC2, plus `27` carried-over PM2 diagrams. |
| **Part B — DevOps** | Live Minikube `v1.39.0` (`Kubernetes v1.37.0`) rollout (`9/9` pods `1/1 Running`, `8/8` `/health` `200`, scaling `1→3→1`, update `:v1.0→:v1.1`, rollback `:v1.1→:v1.0`); Prometheus (`13/13` targets `up`) & Grafana (`9` panels) with live-tested `AspirraServiceDown` alert; GitHub Actions & Jenkins EC2 pipelines behind a manual approval gate (live AWS execution pending operator credentials). |
| **Part C — Project Management** | Reconciled Jira Sprints 1–3 (`46/46 SP`, `48/48 SP`, and `48 SP` active in Sprint 3 `id 72`), generated 4 Matplotlib analytics charts, and recorded `-2.1%` cumulative effort variance against C9 capacity. |
| **Part D — Traceability** | Verified `301` explicit repository paths and `7` wildcard patterns (`0` broken paths, `0` empty cells) linking every diagram to code, tests, Kubernetes manifests, monitoring config, CI/CD, and Jira. |

---

## 2. Part A — Design

### A.1 Activity Diagram (Main Business Flow, `PM3-01`)

The UML 2.x Activity diagram ([`01-goal-to-schedule-activity.puml`](Part%20A%20%E2%80%94%20Design/Activity%20Diagrams/01-goal-to-schedule-activity.puml)) traces Aspirra's primary workflow across six swimlanes (`Student`, `Student & Academic Services`, `GoalPlannerService`, `IAIProvider`, `Milestone Services`, and `NotificationService`). Every action node, guard condition, retry loop, parallel fork/join, and error return maps to implemented controllers, services, and xUnit/Moq tests.

![Main Goal-to-Schedule Activity Diagram](Part%20A%20%E2%80%94%20Design/Activity%20Diagrams/01-goal-to-schedule-activity.png)

#### Walkthrough & Code Mapping

| Step | Swimlane & Controller | Service / Domain Logic | Outcomes & Error Branches | Verified Tests (`tests/`) |
| --- | --- | --- | --- | --- |
| 1. Profile & availability | `StudentService` · `ProfilesController` (`GET`/`POST /api/profiles/{studentId}`) | `StudentProfileService.GetProfileAsync`, `CreateProfileAsync` | `200`/`201`; `400 REQUIRED_FIELD` / `INVALID_TIME_SLOT`; `409 DUPLICATE_PROFILE` | `StudentService.Tests` (`TC_01_1_01`–`TC_01_4_03`) |
| 2. Create academic goal | `AcademicService` · `GoalsController` (`POST /api/goals`) | `GoalService.CreateGoalAsync`, `IGoalRepository.AddAsync` | `201 Created` (`Active`); `400 REQUIRED_FIELD` / `INVALID_DATE` → retry loop | `AcademicService.Tests` (`TC_02_1_02`–`TC_02_1_08`) |
| 3. Request AI study plan | `GoalPlannerService` · `PlansController` (`POST /api/plans/generate`) | `GoalPlannerService.GeneratePlanAsync` | `400 REQUIRED_FIELD` if `GoalText` is blank | `PlansControllerTests` (`TC_05_1_01`) |
| 4. Generate & validate AI plan | `IAIProvider` → `GoalPlannerService` | `IAIProvider.GenerateAsync`, `IsValidAiPlan` | `503 AI_UNAVAILABLE` → retry or manual fallback; `400 PLAN_INVALID` → retry | `GeneratePlanMoqTests` (`TC_05_2_02`–`TC_05_2_05`) |
| 5. Persist plan draft | `GoalPlannerService` | `IPlanDraftRepository.AddAsync` + `SaveChangesAsync` | `201 Created` (`PlanStatus.Draft` with `Milestone` & `PlanTask` items) | `GeneratePlanMoqTests` (`TC_05_2_01`) |
| 6a. Review gate: Edit | `Student` → `GoalPlannerService` (`PUT /api/plans/{draftId}`) | `UpdateDraftAsync`, `IsValidInput` | `200 OK`; `404 NOT_FOUND`; `409 PLAN_NOT_EDITABLE`; `400 PLAN_INVALID` | `PlansControllerTests` (`TC_05_4_01`, `TC_05_5_01`) |
| 6b. Review gate: Discard | `Student` → `GoalPlannerService` (`POST /api/plans/{draftId}/discard`) | `DiscardAsync`, `IPlanDraftRepository.Remove` | `204 No Content` (flow ends); `404 NOT_FOUND` | `PlansControllerTests` (`TC_05_3_01`, `TC_05_3_04`) |
| 7. Review gate: Approve | `Student` → `GoalPlannerService` → `AcademicService` (`POST /api/plans/{draftId}/approve`) | `ApproveAsync`, `HttpGoalClient.GoalExistsAsync`, `PlanDraft.Approve()` | `200 OK` (`Draft → Approved` or idempotent); `404 GOAL_NOT_FOUND` | `GoalPlannerMoqTests` (`TC_05_6_01`–`TC_05_6_06`) |
| 8a. Fork 1: Course progress | `CourseService` · `CoursesController` (`POST /api/courses`, `GET .../progress`) | `CourseService`, `HttpAssessmentClient.GetAssignmentsAsync` | `201`/`200`; `400 REQUIRED_FIELD`; `409 DUPLICATE_COURSE`; `404 NOT_FOUND` | `CourseService.Tests` (`TC_03_1_01`–`TC_03_3_03`) |
| 8b. Fork 1: Assessments | `AssessmentService` · `AssignmentsController`, `ExamsController` | `AssessmentService.AddAssignmentAsync`, `SetAssignmentStatusAsync`, `AddExamAsync` | `201`/`200`; `400 REQUIRED_FIELD` / `INVALID_DATE` / `INVALID_STATUS` | `AssessmentServiceTests` (`TC_04_1_01`–`TC_04_4_02`) |
| 9. Fork 2: Habit & streak | `HabitService` · `HabitsController` (`POST /api/habits`, `.../complete`) | `HabitService.CreateHabitAsync`, `LinkToGoalAsync`, `CompleteHabitAsync` | `201`/`200` (same-day idempotent, updates `CurrentStreak`); `400`/`404` | `CompleteHabitMoqTests` (`TC_13_1_01`–`TC_13_4_02`) |
| 10. Fork 3: Skill milestone | `SkillService` · `SkillsController` (`POST /api/skills`) | `SkillService.AddSkillAsync`, `Skill.Activate()` | `201` (`New → Active`); `409 DUPLICATE_SKILL`; `400 INVALID_TYPE`/`INVALID_LEVEL` | `AddSkillMoqTests` (`TC_10_1_01`–`TC_10_1_22`) |
| 11. Deadline reminders | `NotificationService` · `NotificationsController` (`.../deadline-reminders`, `.../retry`) | `HttpAssessmentClient.GetDeadlinesAsync`, `IEmailGateway.SendAsync` | `200` (`Pending → Sent`); `Pending → Failed` + retry (`200` / `502 SEND_FAILED`) | `DeadlineRemindersMoqTests` (`TC_18_1_01`–`TC_18_1_31`) |
| 12. Complete goal | `Student` → `AcademicService` (`POST /api/goals/{goalId}/complete`) | `GoalService.CompleteGoalAsync`, `Goal.Complete()` | `200` (`Active → Completed` / idempotent); `400 INVALID_TRANSITION`; `404` | `GoalStateTransitionTests` (`TC_02_4_01`–`TC_02_4_09`) |

---

### A.2 Updated UML 2.x Container Diagrams (`PM3-02`)

All Container and Component diagrams under `docs/PM1/Part A — Design/` were updated using native UML 2.x PlantUML (`skinparam componentStyle uml2`, `portin`/`portout` boundary squares, provided lollipops, required sockets, and `-(0-` assembly connectors; zero `C4_*` macros) and rendered with PlantUML `1.2026.10`. Between PM1 and PM3:

- **8 services are implemented in `.NET 10`:** PM2 added `SkillService` (FR-10) and `NotificationService` (FR-18) alongside the 6 Sprint 1 services (`Student`, `Academic`, `Course`, `Assessment`, `GoalPlanner`, `Habit`). The remaining 12 services stay marked as planned (`Dockerfile` stubs on disk).
- **Observability boundary ports:** All 8 implemented services expose `GET /health` (`IHealthCheck / /metrics`), wired to `Prometheus`, `Blackbox Exporter`, and `Grafana` (`IPromQL` / `IGrafana`) in `Aspirra-Container-Diagram.puml`, `Container-Diagram-Overview.puml`, and the 5 owner split views.
- **Architectural invariants preserved:** `20` services, `20` isolated PostgreSQL schemas, and `36` cross-service/external domain dependencies (`31` internal + `4` `IAIProvider` + `1` `IEmailGateway`).

![Aspirra Full System UML 2.x Container Diagram](../PM1/Part%20A%20%E2%80%94%20Design/Container%20Diagrams/Aspirra-Container-Diagram.png)

![Aspirra Container Overview — 20 Services & Monitoring](../PM1/Part%20A%20%E2%80%94%20Design/Container%20Diagrams/split/Container-Diagram-Overview.png)

#### Owner Split Container Views (FR-01–FR-20)

![Container Split — Ahmed Mohamed Ahmed (FR-01 to FR-04)](../PM1/Part%20A%20%E2%80%94%20Design/Container%20Diagrams/split/Container-Diagram-Ahmed.png)

![Container Split — Yomna Mohamed Fekry (FR-05 to FR-08)](../PM1/Part%20A%20%E2%80%94%20Design/Container%20Diagrams/split/Container-Diagram-Yomna.png)

![Container Split — Arwa Mohey Hamdy (FR-09 to FR-12)](../PM1/Part%20A%20%E2%80%94%20Design/Container%20Diagrams/split/Container-Diagram-Arwa.png)

![Container Split — Mostafa Khamis Abozead (FR-13 to FR-16)](../PM1/Part%20A%20%E2%80%94%20Design/Container%20Diagrams/split/Container-Diagram-Mostafa.png)

![Container Split — Muhammed Hany Hamdy (FR-17 to FR-20)](../PM1/Part%20A%20%E2%80%94%20Design/Container%20Diagrams/split/Container-Diagram-Muhammed.png)

---

### A.3 Updated UML 2.x Component Diagrams (`PM3-02`)

All 8 implemented `.NET 10` service Component diagrams (`01`, `02`, `03`, `04`, `05`, `10`, `13`, `18`) now include `IHealthCheck` boundary ports mapped to Kubernetes probes and Prometheus monitoring. In particular, `10-skill-service-component.puml` and `18-notification-service-component.puml` were aligned with the real PM2 code (`SkillsController`, `SkillRepository`, `SkillDbContext`, `NotificationsController`, `HttpAssessmentClient`, `LoggingEmailGateway`, `NotificationDbContext`) while retaining their planned required ports (`ICareer`, `IScheduling`, `IHabit`, `IPrediction`). The 12 planned Component diagrams (`06`, `07`, `08`, `09`, `11`, `12`, `14`, `15`, `16`, `17`, `19`, `20`) remain synchronized with [`Interfaces.md`](../PM1/Part%20A%20%E2%80%94%20Design/Architecture%20Diagrams/Interfaces/Interfaces.md).

| # | FR | Service | Owner | DB Schema | Provided Interface | Internal / External Deps |
| --- | --- | --- | --- | --- | --- | --- |
| `01` | `FR-01` | Student Service (`.NET 10`) | Ahmed | `student` | `IStudentProfile` | `0` internal |
| `02` | `FR-02` | Academic Service (`.NET 10`) | Ahmed | `academic` | `IGoal` | `0` internal |
| `03` | `FR-03` | Course Service (`.NET 10`) | Ahmed | `course` | `ICourse` | `1` (`IAssessment`) |
| `04` | `FR-04` | Assessment Service (`.NET 10`) | Ahmed | `assessment` | `IAssessment` | `0` internal |
| `05` | `FR-05` | Goal Planner Service (`.NET 10`) | Yomna | `goal_planner` | `IGoalPlanner` | `1` (`IGoal`) + `IAIProvider` |
| `10` | `FR-10` | Skill Service (`.NET 10`) | Arwa | `skill` | `ISkill` | `1` (`ICareer`, planned) |
| `13` | `FR-13` | Habit Service (`.NET 10`) | Mostafa | `habit` | `IHabit` | `0` internal |
| `18` | `FR-18` | Notification Service (`.NET 10`) | Muhammed | `notification` | `INotification` | `4` (`IAssessment` impl; `IScheduling`, `IHabit`, `IPrediction` planned) + `IEmailGateway` |

![Student Service Component Diagram](../PM1/Part%20A%20%E2%80%94%20Design/Component%20Diagrams/student-service-component-diagram.png)

![Academic Service Component Diagram](../PM1/Part%20A%20%E2%80%94%20Design/Component%20Diagrams/academic-service-component-diagram.png)

![Course Service Component Diagram](../PM1/Part%20A%20%E2%80%94%20Design/Component%20Diagrams/course-service-component-diagram.png)

![Assessment Service Component Diagram](../PM1/Part%20A%20%E2%80%94%20Design/Component%20Diagrams/assessment-service-component-diagram.png)

![Goal Planner Service Component Diagram](../PM1/Part%20A%20%E2%80%94%20Design/Component%20Diagrams/goal-planner-service-component-diagram.png)

![Skill Service Component Diagram](../PM1/Part%20A%20%E2%80%94%20Design/Component%20Diagrams/skill-service-component-diagram.png)

![Habit Service Component Diagram](../PM1/Part%20A%20%E2%80%94%20Design/Component%20Diagrams/habit-service-component-diagram.png)

![Notification Service Component Diagram](../PM1/Part%20A%20%E2%80%94%20Design/Component%20Diagrams/notification-service-component-diagram.png)

*Note:* All 20 service Component `.puml`/`.png` pairs (the 8 implemented above plus 12 planned services `06`–`09`, `11`–`12`, `14`–`17`, `19`–`20`) are indexed in [`Part A — Design/Container & Component Diagrams/README.md`](Part%20A%20%E2%80%94%20Design/Container%20%26%20Component%20Diagrams/README.md) and [`Part D — Traceability/README.md`](Part%20D%20%E2%80%94%20Traceability/README.md).

---

### A.4 UML 2.x Deployment Diagram (`PM3-03`)

The UML 2.x Deployment diagram ([`aspirra-deployment-diagram.puml`](Part%20A%20%E2%80%94%20Design/Deployment%20Diagrams/aspirra-deployment-diagram.puml), rendered at `2210 x 2992` px) maps 1:1 to every Kubernetes manifest, monitoring resource, CI/CD workflow, GHCR image, and AWS EC2 production host definition in the repository.

![Aspirra UML 2.x Deployment Diagram](Part%20A%20%E2%80%94%20Design/Deployment%20Diagrams/aspirra-deployment-diagram.png)

#### 1:1 Diagram-to-Manifest Correspondence

| Deployment Element | Stereotype | Key Configuration | Source File(s) |
| --- | --- | --- | --- |
| `Minikube Cluster` | `<<Kubernetes Cluster>>` | Minikube `v1.39.0`, `docker` driver, `containerd 2.3.4`, K8s `v1.37.0`, `2` vCPU / `1900 MiB` RAM | [`Part B — DevOps/kubernetes-minikube.md`](Part%20B%20%E2%80%94%20DevOps/kubernetes-minikube.md) |
| `namespace: aspirra` | `<<Namespace>>` | Logical isolation boundary (`app.kubernetes.io/part-of: aspirra`) | [`k8s/namespace.yaml`](../../k8s/namespace.yaml) |
| `aspirra-config` | `<<ConfigMap>>` | `ASPNETCORE_ENVIRONMENT=Development`, `POSTGRES_DB=aspirra`, `Services__AcademicService`, `Services__AssessmentService` | [`k8s/configmap.yaml`](../../k8s/configmap.yaml) |
| `aspirra-secrets` | `<<Secret>>` | `Opaque`: `POSTGRES_USER`, `POSTGRES_PASSWORD`, `ConnectionStrings__Default` | [`k8s/secret.example.yaml`](../../k8s/secret.example.yaml) |
| `aspirra-db-pvc` & `aspirra-db` | `<<PVC>>` + `<<Deployment>>` + `<<Service>>` | `1Gi` `ReadWriteOnce`, `postgres:16` (`Recreate`), `pg_isready` (`5s`/`15s`), `ClusterIP :5432`, 8 schemas | [`k8s/postgres.yaml`](../../k8s/postgres.yaml) |
| 8 Microservices (`:8080`) | `<<Service>>` + `<<Deployment>>` + `<<Container Image>>` | `aspirra/<service>:v1.0`, `ClusterIP :8080`, `GET /health` probes (`10s`/`20s`), `50m/64Mi`–`250m/256Mi` | [`k8s/services/*.yaml`](../../k8s/services/student-service.yaml) |
| `namespace: monitoring` | `<<Namespace>>` + `<<Deployment>>` | `prometheus:v2.55.1` (`:30090`), `blackbox-exporter:v0.25.0` (`:9115`), `grafana:11.3.1` (`:30300`, 9 panels) | [`k8s/monitoring/*.yaml`](../../k8s/monitoring/namespace.yaml) |
| `GitHub Actions` & `ghcr.io` | `<<CI/CD Runner>>` + `<<Container Registry>>` | `Aspirra.slnx` tests, SonarCloud (`AIU-SoftWave_Aspirra`), 8-image Buildx matrix (`:latest`, `:<sha>`) | [`.github/workflows/ci.yml`](../../.github/workflows/ci.yml) |
| `AWS EC2 Host` | `<<Cloud Host>>` + `<<Execution Environment>>` | `t3.micro` (TCP `22, 80, 5011–5018`), `docker-compose.prod.yml` (`5011–5018:8080`) + `postgres:16` | [`docker-compose.prod.yml`](../../docker-compose.prod.yml), [`devops/aws/provision-ec2.sh`](../../devops/aws/provision-ec2.sh) |

---

### A.5 Carried-Over PM2 Behavioral & Class Diagrams

All `7` updated Class diagrams (`00-pm2-scenario-class-diagram`, `02-academic-service`, `03-course-service`, `05-goal-planner-service`, `13-habit-service`, `skill-service`, `notification-service`) and `20` behavioral diagrams (`5` scenarios × Object, Sequence, Collaboration, and State diagrams) from PM2 carry forward unchanged in [`docs/PM2/Part A — Design/`](../PM2/Part%20A%20%E2%80%94%20Design/README.md) and [`docs/PM2/report.md`](../PM2/report.md). Each scenario's state machine and `Moq.Verify` message order remains enforced by the `190/190` passing test suite.

| Scenario (Owner) | Service | Behavioral & State Artifacts (`docs/PM2/Part A — Design/`) | Tests |
| --- | --- | --- | ---: |
| Complete Goal (Ahmed) | `AcademicService` | `01-ahmed-complete-goal-{object,sequence,collaboration}`, `01-goal-state` | 37 |
| Generate Goal Plan (Yomna) | `GoalPlannerService` | `generate-goal-plan-{object,sequence,collaboration}`, `plan-draft-state` | 25 |
| Complete Habit + Streak (Mostafa) | `HabitService` | `complete-habit-{object,sequence,collaboration}`, `habit-state` | 24 |
| Add Skill (Arwa) | `SkillService` | `add-skill-{object,sequence,collaboration}`, `skill-state` | 30 |
| Send Deadline Reminders (Muhammed) | `NotificationService` | `deadline-reminders-{object,sequence,collaboration}`, `notification-state` | 37 |

---

## 3. Part B — DevOps

### B.1 Kubernetes Manifests & Minikube Operations (`PM3-04`)

All 8 implemented .NET 10 services and PostgreSQL 16 (`aspirra-db`) were deployed into the `aspirra` namespace on local Minikube `v1.39.0` (`docker` driver, `containerd 2.3.4`, `Kubernetes v1.37.0`, `2` vCPU / `1900 MiB` RAM). Configuration is split between `ConfigMap/aspirra-config` (`k8s/configmap.yaml`) and imperative `Secret/aspirra-secrets` (from `k8s/secret.example.yaml`, with `k8s/secret.yaml` gitignored). `aspirra-db` mounts a `1Gi` `ReadWriteOnce` PVC (`aspirra-db-pvc`) under `strategy.type: Recreate`. Each service requests `50m` CPU / `64Mi` RAM (`250m`/`256Mi` limits) and exposes `GET /health` readiness (`10s` delay, `5s` period) and liveness (`20s` delay, `10s` period) probes on port `8080`.

#### Verified Minikube Operations (`docs/PM3/Part B — DevOps/kubernetes-minikube.md`)

1. **Dry-run & rollout:** `kubectl apply --dry-run=client -f k8s/ -R` validated all `22` objects; rollout brought `9/9` pods (`8` microservices + `aspirra-db`) to `1/1 Running` (`0` restarts) and bound `aspirra-db-pvc` (`1Gi` RWO).
2. **`/health` probes:** Via `kubectl port-forward`, all `8/8` microservices returned `{"status":"healthy"} (HTTP 200)`.
3. **Scaling (`1 → 3 → 1`):** `kubectl scale deployment/academic-service --replicas=3 -n aspirra` brought `3/3` `academic-service` pods to `1/1 Running`, then scaled cleanly back to `1`.
4. **Rolling update (`:v1.0 → :v1.1`):** `kubectl set image deployment/academic-service academic-service=aspirra/academic-service:v1.1 -n aspirra` rolled out revision `2` (`academic-service-5f6c8d8c78-vrskv`) before terminating the old pod.
5. **Rollback (`:v1.1 → :v1.0`):** `kubectl rollout undo deployment/academic-service -n aspirra` created revision `3`, restored image `aspirra/academic-service:v1.0`, and verified `GET /health` returned `{"status":"healthy"} (HTTP 200)`.

```text
$ kubectl get pods,svc,deployments -n aspirra
NAME                                        READY   STATUS    RESTARTS   AGE
pod/academic-service-d967c6bf5-jgnzd        1/1     Running   0          24s
pod/aspirra-db-857df9588f-mwhs8             1/1     Running   0          100s
pod/assessment-service-b85cc68c6-r789c      1/1     Running   0          100s
pod/course-service-7b5d575cbc-55jzr         1/1     Running   0          100s
pod/goal-planner-service-5549db5976-fwhj6   1/1     Running   0          100s
pod/habit-service-78ff96cb96-mqrtt          1/1     Running   0          100s
pod/notification-service-cddddc489-cswgl    1/1     Running   0          100s
pod/skill-service-fcfffcd7f-8bk8h           1/1     Running   0          100s
pod/student-service-7c7ddc79d9-ctvqc        1/1     Running   0          99s
```

---

### B.2 Prometheus & Grafana Monitoring and Alerting (`PM3-05`)

The self-contained observability stack in `k8s/monitoring/` deploys `prometheus:v2.55.1` (`NodePort 30090`), `blackbox-exporter:v0.25.0` (`ClusterIP :9115`), and `grafana:11.3.1` (`NodePort 30300`) into namespace `monitoring`. Because the 8 microservices expose JSON `/health` endpoints, Blackbox Exporter runs `http_2xx` probes and exports `probe_success` and `probe_duration_seconds`, while `kubernetes-cadvisor` collects per-pod CPU and memory metrics across `aspirra`.

#### Observed Healthy Baseline (`13/13` Targets UP · `9`-Panel Dashboard)

All `13` Prometheus scrape targets (`8` `aspirra-services-health`, `blackbox-exporter`, `prometheus`, `kubernetes-apiservers`, `kubernetes-cadvisor`, `kubernetes-nodes`) reported `health=up` (`probe_success = 1`), and Grafana displayed `8` services up, `0` firing alerts, `9` running containers, and `537 MiB` total working-set memory (`26.85 MiB` for `aspirra-db` and `54.86`–`73.73 MiB` across the 8 .NET pods).

![Prometheus Active Targets — 13/13 UP](Part%20B%20%E2%80%94%20DevOps/screenshots/prometheus-targets-up.png)

![Grafana Dashboard — Healthy Cluster Overview (9 Panels)](Part%20B%20%E2%80%94%20DevOps/screenshots/grafana-dashboard-healthy.png)

#### Live `AspirraServiceDown` Alert Trigger & Recovery

`alerts.yml` defines `AspirraServiceDown` (`expr: probe_success{job="aspirra-services-health"} == 0`, `for: 30s`, `severity: critical`). Scaling `skill-service` to `0` replicas (`kubectl scale deployment/skill-service --replicas=0 -n aspirra`) drove `probe_success{service="skill-service"}` to `0`, transitioning `AspirraServiceDown` through `pending` (`t+15s`) to `firing` (`t+45s`). Scaling `skill-service` back to `1` restored `1/1 Running` (`probe_success = 1` for all 8 services) and cleared all active alerts.

![Prometheus Alerts Firing — AspirraServiceDown on skill-service](Part%20B%20%E2%80%94%20DevOps/screenshots/prometheus-alerts-firing.png)

![Grafana Dashboard — Alert Firing State (7/8 Up, 1 Critical Alert)](Part%20B%20%E2%80%94%20DevOps/screenshots/grafana-dashboard-alert-firing.png)

---

### B.3 AWS EC2 Automated Deployment with Manual Approval (`PM3-06`)

Both CI/CD pipelines automate testing, SonarCloud analysis, multi-service GHCR image builds, and EC2 rollout behind a mandatory human approval gate (`docs/PM3/Part B — DevOps/aws-ec2-deployment.md`):

- **GitHub Actions (`.github/workflows/ci.yml`):** Expanded the `docker` Buildx matrix to all `8` implemented microservices (`ghcr.io/aiu-softwave/aspirra/<service>:latest` and `:<sha>`). The `deploy-ec2` job requires `push` to `main` or `develop`, `needs: [test, sonar, docker]`, and `environment: production` (pausing for Required Reviewer approval). After approval, it validates `EC2_HOST`, `EC2_USER`, and `EC2_SSH_KEY`, writes an ephemeral `0600` SSH key with an `EXIT` cleanup trap, copies `docker-compose.prod.yml` to `~/aspirra/`, runs `docker compose pull && up -d --remove-orphans`, and probes `/health` across host ports `5011`–`5018`.
- **Jenkins (`Jenkinsfile`):** Adds `Manual Approval` (`input message: 'Approve deployment to AWS EC2?'`, 30-minute timeout) and `Deploy to AWS EC2` using `ec2-host`, `ec2-user`, and `ec2-ssh-key` credentials (skipping cleanly when absent on a local controller).
- **Production Compose & Provisioning (`docker-compose.prod.yml`, `devops/aws/provision-ec2.sh`):** Defines `postgres:16` (`aspirra-db`) plus all `8` GHCR service containers on ports `5011`–`5018:8080`, paired with an idempotent `t3.micro` provisioning script opening TCP `22`, `80`, and `5011`–`5018` and installing Docker Engine & Compose v2 (`curl --proto '=https' --tlsv1.2`).

> **Live AWS EC2 Deployment & Manual Approval Verified (`2026-12-15`):** Provisioned `i-0c3410463e26e0e6c` (`t3.micro`, AL2023, Public IP `54.152.67.108`, SG `sg-0a8e5297954f44509`) in `us-east-1` (`Docker 25.0.14`, `Docker Compose v5.8.1`, `2.0Gi` swap) with GitHub Environment `production` (Required Reviewer `AbooSalh`) and Secrets `EC2_HOST`, `EC2_USER`, `EC2_SSH_KEY`. In GitHub Actions run [`49596238336`](https://github.com/AIU-SoftWave/Aspirra/actions/runs/49596238336), `test`, `sonar` (SonarCloud Quality Gate **Passed**), and all `8` `docker` GHCR pushes succeeded, `deploy-ec2` paused for manual approval (Deployment `8574674471`), `AbooSalh` approved, `deploy-ec2` succeeded, all `9/9` containers reported `Up (healthy)`, and all `8/8` endpoints (`http://54.152.67.108:5011..5018/health`) returned `{"status":"healthy"}`.

---

### B.4 Test Suite & CI/CD Baseline

Running the full solution suite locally (`dotnet test Aspirra.slnx -c Release`) passed all **190 tests** across the 8 test projects (`0` failed, `0` skipped), and GitHub Actions run [`49596238336`](https://github.com/AIU-SoftWave/Aspirra/actions/runs/49596238336) passed the SonarCloud `AIU-SoftWave_Aspirra` quality gate (`new_security_rating: A`, `new_coverage >= 80%`) and deployed all 8 GHCR services to AWS EC2.

| Test Project | Tests | Passed | Failed | Primary Coverage Scope |
| --- | ---: | ---: | ---: | --- |
| `StudentService.Tests` | 14 | 14 | 0 | Profile CRUD, time-slot validation, duplicate guard |
| `AcademicService.Tests` | 37 | 37 | 0 | Goal CRUD, `IGoalRepository` Moq, state machine (`Active`/`Completed`/`Archived`) |
| `CourseService.Tests` | 11 | 11 | 0 | Course CRUD, progress computation & `/health` API smoke |
| `AssessmentService.Tests` | 11 | 11 | 0 | Assignments, exams, upcoming deadlines |
| `GoalPlannerService.Tests` | 26 | 26 | 0 | `IAIProvider` & `IGoalClient` Moq, draft edit/discard/approve & `/health` API |
| `HabitService.Tests` | 24 | 24 | 0 | `IHabitRepository` Moq, streak increments, idempotent completion |
| `SkillService.Tests` | 30 | 30 | 0 | `ISkillRepository` Moq, duplicate check, `New → Active` state guard |
| `NotificationService.Tests` | 37 | 37 | 0 | `IAssessment` & `IEmailGateway` Moq, `Pending`/`Sent`/`Failed` retry |
| **Total** | **190** | **190** | **0** | **All 8 implemented microservices (0 failed, 0 skipped)** |

---

## 4. Part C — Project Management

### C.1 Sprint 1–3 Plan & Jira Sprint 3 Snapshot (`PM3-07`)

Sprint records are sourced directly from Jira Scrum (`https://aspirra.atlassian.net`, project `SCRUM`, board `1`) as of **2026-12-15**. Sprint 3 (`id 72`, `2026-11-29` → `2026-12-19`, 15 working days = `75 SP` ceiling) holds `48 SP` across `16` tasks (`33 SP` in PM3 Epic `SCRUM-190` + `15 SP` in PM4 Epic `SCRUM-191`), staying below the standard 2-week `50 SP` team capacity (`96.0%`).

| Sprint | Jira ID | Dates | State | Items | Planned (SP) | Completed (SP) | Commitment Error |
| --- | --- | --- | --- | --- | ---: | ---: | ---: |
| **Sprint 1 — Foundation** | `1` / `6` | 2026-10-22 → 2026-11-04 *(closed 2026-10-28)* | Closed | 16 stories (`SCRUM-101`–`144`) | 46 | 46 | `0.0%` |
| **Sprint 2 — Design & DevOps** | `39` | 2026-11-12 → 2026-11-28 | Active *(close-out)* | 15 tasks (`SCRUM-175`–`189`) | 48 | 48 | `0.0%` |
| **Sprint 3 — Design, DevOps & Final Delivery** | `72` | 2026-11-29 → 2026-12-19 *(snapshot 2026-12-15)* | Active | 16 tasks (`SCRUM-192`–`207`) | 48 | 0 *(19 SP In Progress)* | `-100.0%` mid-sprint |
| **Total (Sprints 1–3)** | `1/6, 39, 72` | **2026-10-22 → 2026-12-19** | — | **47 workitems** | **142** | **94** *(48 active)* | **`-2.1%` vs. C9** |

#### Jira Sprint 3 (`id 72`) Workitem Breakdown (`SCRUM-190` / `SCRUM-191`)

| ID | Jira Key | Epic | GitHub | Owner | SP | Jira Status (2026-12-15) |
| --- | --- | --- | --- | --- | ---: | --- |
| `PM3-01` | `SCRUM-192` | `SCRUM-190` | `#84` | Yomna | 3 | In Progress |
| `PM3-02` | `SCRUM-193` | `SCRUM-190` | `#85` | Yomna | 5 | In Progress |
| `PM3-03` | `SCRUM-194` | `SCRUM-190` | `#89` | Muhammed | 3 | Idea |
| `PM3-04` | `SCRUM-195` | `SCRUM-190` | `#86` | Ahmed | 5 | In Progress |
| `PM3-05` | `SCRUM-196` | `SCRUM-190` | `#90` | Mostafa | 5 | Idea |
| `PM3-06` | `SCRUM-197` | `SCRUM-190` | `#87` | Ahmed | 3 | In Progress |
| `PM3-07` | `SCRUM-198` | `SCRUM-190` | `#88` | Arwa | 3 | In Progress |
| `PM3-08` | `SCRUM-199` | `SCRUM-190` | `#92` | Ahmed | 3 | Idea |
| `PM3-09` | `SCRUM-200` | `SCRUM-190` | `#91` | Muhammed | 3 | Idea |
| `PM4-01`..`07` | `SCRUM-201`–`207` | `SCRUM-191` | `#94`–`#100` | Team (7 tasks) | 15 | Idea |

#### Live Jira Board, Backlog & Sprint Insights (`https://aspirra.atlassian.net`)

![Jira Sprint 3 Scrum Board](Part%20C%20%E2%80%94%20Project%20Management/screenshots/jira-sprint3-board.png)

![Jira Backlog and Sprints 2-3](Part%20C%20%E2%80%94%20Project%20Management/screenshots/jira-backlog-sprints.png)

![Jira Sprint 2 Insights & Burndown](Part%20C%20%E2%80%94%20Project%20Management/screenshots/jira-sprint2-insights-burndown.png)

![Jira Sprint 3 Insights & Burndown](Part%20C%20%E2%80%94%20Project%20Management/screenshots/jira-sprint3-insights-burndown.png)

---

### C.2 Sprint Burndown Charts (Sprints 1–3)

All four charts below are reproducibly generated from verified Jira `customfield_10016` story points and `resolutiondate` timestamps via [`generate_charts.py`](Part%20C%20%E2%80%94%20Project%20Management/generate_charts.py).

![Sprint 1 Planned vs. Actual Burndown](Part%20C%20%E2%80%94%20Project%20Management/charts/sprint-1-burndown.png)

![Sprint 2 Planned vs. Actual Burndown](Part%20C%20%E2%80%94%20Project%20Management/charts/sprint-2-burndown.png)

![Sprint 3 Planned vs. Actual Burndown](Part%20C%20%E2%80%94%20Project%20Management/charts/sprint-3-burndown.png)

---

### C.3 Whole-Project Estimation Error Over Time

Using `Estimation Error (%) = ((Actual - Estimated) / Estimated) × 100`, Sprints 1 and 2 closed with **`0.0%` commitment error** (`46/46 SP` and `48/48 SP`), and projected 3-sprint total output (`142 SP`) tracks within **`-2.1%`** of the original C9 3-sprint cumulative baseline (`145 SP`). The `-52.1%` (Sprint 2) and `-68.3%` (Sprint 3) variance on the product-only curve stems from prioritizing graded PM2/PM3/PM4 milestone sprints rather than velocity shortfall.

![Whole-Project Estimation Error Over Time](Part%20C%20%E2%80%94%20Project%20Management/charts/estimation-error-over-time.png)

| Checkpoint | Date | Estimated | Actual / Observed | Error (%) | Interpretation |
| --- | --- | ---: | ---: | ---: | --- |
| C10 PERT (Sprint 1 scope) | 2026-10-22 | 46.00 d | 50.08 d *(expected)* | `+8.9%` | PERT predicted a `+4.08` d risk buffer |
| C10 PERT (Full backlog, 73 stories) | 2026-10-22 | 225.00 d | 249.00 d *(expected)* | `+10.7%` | Single-point estimate was `10.7%` optimistic |
| Sprint 1 close-out (`SCRUM-101`–`144`) | 2026-10-28 | 46 SP | 46 SP | `0.0%` | All 16 stories completed 7 days early |
| Sprint 2 close-out (`SCRUM-175`–`189`) | 2026-11-28 | 48 SP | 48 SP | `0.0%` | Cumulative effort `94 vs. 96 SP` (`-2.1%`) |
| Sprint 2 (Product-only backlog burn) | 2026-11-28 | 96 SP | 46 SP | `-52.1%` | PM2 design/DevOps sprint paused product burn |
| Sprint 3 snapshot (`SCRUM-192`–`207`) | 2026-12-15 | 48 SP | 0 SP *(19 In Progress)* | `-100.0%` | Mid-sprint snapshot before Jira close-out |
| Sprint 3 target (`SCRUM-190` + `191`) | 2026-12-19 | 145 SP | 142 SP *(target)* | `-2.1%` | Cumulative effort stays within `2.1%` of C9 |

---

## 5. Part D — Traceability

### D.1 Master PM3 Deliverable Matrix (`PM3-01` – `PM3-09`, `#84` – `#93`)

The complete Design → Code / Tests / Kubernetes / Monitoring / CI/CD / Jira matrix is maintained in [`Part D — Traceability/README.md`](Part%20D%20%E2%80%94%20Traceability/README.md).

| ID | Jira | GitHub | Owner | SP | Design Artifact(s) | Code / Manifests / Pipelines | Verified Checks |
| --- | --- | --- | --- | ---: | --- | --- | --- |
| `PM3-01` | `SCRUM-192` | `#84` | Yomna | 3 | `01-goal-to-schedule-activity.puml` / `.png` | 8 service controllers (`src/Services/*/Controllers/`) | `190/190` unit/Moq/API tests; PlantUML `1.2026.10` |
| `PM3-02` | `SCRUM-193` | `#85` | Yomna | 5 | `Aspirra-Container-Diagram`, `6` split views, `20` Component diagrams, `Interfaces.md` | `8` `.NET 10` services + `12` planned `Dockerfile`s, `Aspirra.slnx`, `k8s/`, `k8s/monitoring/` | `20` services, `20` schemas, `36` deps, `0` `C4_*` macros |
| `PM3-03` | `SCRUM-194` | `#89` | Muhammed | 3 | `aspirra-deployment-diagram.puml` / `.png` | `k8s/*.yaml`, `k8s/services/*.yaml`, `k8s/monitoring/*.yaml`, `.github/workflows/ci.yml`, `docker-compose.prod.yml` | `2210 x 2992` px (`0` warnings), 1:1 manifest correspondence |
| `PM3-04` | `SCRUM-195` | `#86` | Ahmed | 5 | `Part B — DevOps/kubernetes-minikube.md` | `k8s/namespace.yaml`, `configmap.yaml`, `secret.example.yaml`, `postgres.yaml`, `k8s/services/*.yaml`, `docker-compose.yml` | Dry-run passed; `9/9` pods Running; scale/update/rollback verified |
| `PM3-05` | `SCRUM-196` | `#90` | Mostafa | 5 | `Part B — DevOps/prometheus-grafana.md` + 4 screenshots | `k8s/monitoring/{namespace,blackbox-exporter,prometheus-config,prometheus-deployment,grafana}.yaml` | `13/13` targets `up`; `9`-panel dashboard; `AspirraServiceDown` live-tested |
| `PM3-06` | `SCRUM-197` | `#87` | Ahmed | 3 | `Part B — DevOps/aws-ec2-deployment.md` | `.github/workflows/ci.yml` (`deploy-ec2`), `Jenkinsfile`, `docker-compose.prod.yml`, `devops/aws/provision-ec2.sh` | Run `49596238336` passed; manual approval + `8/8` EC2 `/health` 200 |
| `PM3-07` | `SCRUM-198` | `#88` | Arwa | 3 | `Part C — Project Management/README.md` + 4 PNG charts | `generate_charts.py`, `docs/proposal/{08-C8,09-C9,10-C10}*.md` | Reconciled vs. Jira board `1` (`S1`: 46 SP, `S2`: 48 SP, `S3`: 48 SP) |
| `PM3-08` | `SCRUM-199` | `#92` | Ahmed | 3 | `docs/PM3/README.md`, `report.md`, `report.pdf` | Consolidates Parts A–D + `docs/PM1/` + `docs/PM2/` artifacts | `audit_pdf.py`, `pdffonts`, page-by-page render inspection |
| `PM3-09` | `SCRUM-200` | `#91` | Muhammed | 3 | `Part D — Traceability/README.md` | Full repo (`src/Services/`, `tests/`, `k8s/`, `devops/`, `.github/`, `Jenkinsfile`, `Aspirra.slnx`) | `301` verified paths (`0` broken, `0` empty cells) |

### D.2 Activity, Container, Component, Deployment & PM2 Traceability

1. **Activity steps (12 steps) → Code & Tests:** Every step in `01-goal-to-schedule-activity.puml` maps directly to controller endpoints (`ProfilesController`, `GoalsController`, `PlansController`, `CoursesController`, `AssignmentsController`, `ExamsController`, `HabitsController`, `SkillsController`, `NotificationsController`), HTTP/AI/Email adapters (`HttpGoalClient`, `HttpAssessmentClient`, `MockAIProvider`, `LoggingEmailGateway`), and their test suites in `tests/*.Tests/`.
2. **Level 0/1/2 Architecture → Code, Stubs & Infrastructure:** Each of the `8` implemented services maps to its `src/Services/<Service>/` project, `Dockerfile`, `tests/<Service>.Tests/`, `k8s/services/<service>.yaml`, `k8s/monitoring/prometheus-config.yaml` probe target, `docker-compose.yml`, and `docker-compose.prod.yml` (`5011`–`5018:8080`). Each of the `12` planned services (`06`–`09`, `11`–`12`, `14`–`17`, `19`–`20`) maps to its PM1 Class/ERD diagram, `src/Services/<Service>/Dockerfile` stub, `Interfaces.md` contract, and `08-C8-product-backlog.md` user stories.
3. **Deployment nodes → Manifests & Workflows:** Every Kubernetes, monitoring, CI/CD, GHCR, and AWS EC2 node in `aspirra-deployment-diagram.puml` maps 1:1 to `k8s/`, `k8s/monitoring/`, `.github/workflows/ci.yml`, `Jenkinsfile`, `docker-compose.prod.yml`, and `devops/aws/provision-ec2.sh`.
4. **Carried-over PM2 diagrams → Services & Runtime:** All `7` PM2 Class diagrams and `20` scenario diagrams map through [`docs/PM2/Part D — Traceability/Design-Code-Mapping.md`](../PM2/Part%20D%20%E2%80%94%20Traceability/Design-Code-Mapping.md) into the PM3 Kubernetes and monitoring targets.

### D.3 Matrix Verification Results (`2026-12-15`)

- **Path & cell audit (`Part D — Traceability/README.md`):** `301` explicit repository paths and `7` wildcard patterns verified on disk (`0` broken paths, `0` empty globs, `0` empty table cells).
- **Test suite (`dotnet test Aspirra.slnx -c Release`):** `190 passed, 0 failed, 0 skipped` across all `8` test projects.

---

## 6. Verification Summary & Honest Status

| Check | Outcome | Notes |
| --- | --- | --- |
| `dotnet test Aspirra.slnx -c Release` | **Passed (`190/190`)** | Verified locally across all 8 test projects (`0` failed, `0` skipped) |
| PlantUML UML 2.x rendering (`1.2026.10`) | **Passed** | Activity (`4607x4088`), Deployment (`2210x2992`), Container + 6 splits, 20 Components (`0` `C4_*` macros) |
| Minikube `v1.39.0` (`Kubernetes v1.37.0`) | **Passed** | `9/9` pods Running, `8/8` `/health` `200`, scale `1→3→1`, update `:v1.0→:v1.1`, rollback `:v1.1→:v1.0` |
| Prometheus & Grafana (`monitoring`) | **Passed** | `13/13` targets `up`, `9`-panel dashboard, `AspirraServiceDown` live-fired & auto-cleared |
| AWS EC2 deployment (`PM3-06`) | **Passed** | Run `49596238336`: `sonar` Passed, `production` manual approval → `9/9` containers healthy, `8/8` `54.152.67.108:5011..5018/health` `200` |
| Jira Sprint 3 (`id 72`) & Charts (`PM3-07`) | **Snapshot `2026-12-15`** | `48 SP` committed (`19 SP` In Progress, `0 SP` Done at snapshot; PM3 freeze `2026-12-18`, PM4 due `2026-12-19`) |
| Traceability path audit (`PM3-09`) | **Passed (`301/301`)** | `0` broken paths, `0` empty table cells |
| PDF & Visual Audit (`PM3-08`) | **Passed** | A4 portrait (`docs/PM3/report.pdf`), `audit_pdf.py` clean, `pdffonts` fallback-free, all pages visually inspected |
