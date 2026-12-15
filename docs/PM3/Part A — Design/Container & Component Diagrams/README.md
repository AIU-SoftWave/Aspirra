# PM3-02 — Updated Container & Component Diagrams (UML 2.x)

**Deliverable:** PM3 Part A — Design · Item 2 (`PM3-02`, GitHub `#85`)
**Notation:** Native UML 2.x PlantUML (`skinparam componentStyle uml2`, `portin` / `portout` boundary ports, provided lollipops, required sockets, `-(0-` / `-0)-` ball-and-socket assembly connectors — zero `C4_*` macros)
**Renderer:** `~/.local/bin/plantuml` (`1.2026.10`)

---

## 1. Summary of PM1 → PM3 Updates

Between PM1 and PM3, the Aspirra codebase (`src/Services/`, `Aspirra.slnx`), CI/CD pipelines (`.github/workflows/ci.yml`, `Jenkinsfile`), and runtime infrastructure (Docker Compose, Kubernetes/Minikube, Prometheus & Grafana observability, AWS EC2 deployment) evolved in four key areas:

1. **8 Implemented `.NET 10` Services (up from 6 in PM1):**
   - `SkillService` (FR-10, Arwa Mohey Hamdy) and `NotificationService` (FR-18, Muhammed Hany Hamdy) were implemented in PM2 alongside the 6 Sprint 1 services (`StudentService`, `AcademicService`, `CourseService`, `AssessmentService`, `GoalPlannerService`, `HabitService`).
   - All 8 services target `net10.0`, use EF Core + `Npgsql.EntityFrameworkCore.PostgreSQL` (`10.0.0`) with isolated PostgreSQL 16 schemas, and bundle multi-stage `.NET 10` Dockerfiles.
   - Note on CI/CD reconciliation: `Aspirra.slnx`, `.github/workflows/ci.yml` (`test` and `sonar` jobs), and `Jenkinsfile` build and test all 8 services (`8` service projects + `8` test projects). In `.github/workflows/ci.yml`, the `docker` GHCR matrix still lists only the 6 Sprint 1 images, while `SkillService/Dockerfile` and `NotificationService/Dockerfile` exist on disk for PM3 container/Kubernetes deployment.

2. **PM2 → PM3 Component Diagram Alignment (`10-skill-service-component.puml`, `18-notification-service-component.puml`):**
   - **`10-skill-service-component.puml` (`skill-service-component-diagram.png`):** Replaced stale PM1 placeholders (`GapAnalyzer`, non-existent `SkillGaps` table) with the real `src/Services/SkillService/` architecture: `SkillsController` (`/api/skills`), `HealthController` (`/health`), `SkillService` (`ISkill`), `SkillRepository` (`ISkillRepository`), and `SkillDbContext` (`skill` schema: `Skills`). Preserved the planned `ICareer` required port to `Career Service` so the 36-dependency invariant holds.
   - **`18-notification-service-component.puml` (`notification-service-component-diagram.png`):** Replaced stale PM1 placeholder (`NotificationDispatcher`) with the real `src/Services/NotificationService/` architecture: `NotificationsController` (`/api/notifications`), `HealthController` (`/health`), `NotificationService` (`INotification`), `HttpAssessmentClient` (`IAssessment` → `Assessment Service`), `LoggingEmailGateway` (`IEmailGateway` → `Email Gateway`), `NotificationRepository` (`INotificationRepository`), and `NotificationDbContext` (`notification` schema: `Notifications`). Preserved the 3 planned internal ports (`IScheduling`, `IHabit`, `IPrediction`).

3. **Kubernetes Probes & Prometheus/Grafana Observability (`IHealthCheck / /metrics`):**
   - All 8 implemented services expose `GET /health` (`Controllers/HealthController.cs` in 7 services; minimal API `app.MapGet("/health", ...)` in `CourseService/Program.cs`), wired to Kubernetes `readinessProbe` / `livenessProbe` and Prometheus scraping + Grafana dashboards/alerts in PM3.
   - Added `IHealthCheck` (`Kubernetes / Prometheus`) boundary ports and health endpoints to all 8 implemented Component diagrams (`01`, `02`, `03`, `04`, `05`, `10`, `13`, `18`).
   - Added PM3 `Prometheus` / `Grafana` observability integration (`IHealthCheck / /metrics`, `IPromQL`, `IGrafana`) to `Aspirra-Container-Diagram.puml`, `Container-Diagram-Overview.puml`, and the 5 owner split Container diagrams while keeping all 20 services, 31 internal dependencies, 4 `IAIProvider` dependencies, 1 `IEmailGateway` dependency, and 20 isolated PostgreSQL schemas intact.

4. **Interfaces Specification Traceability (`Interfaces.md`):**
   - Updated the `Notes` traceability section in `Interfaces.md` to reference all 8 implemented domain interfaces (`ISkill` and `INotification` added alongside the 6 Sprint 1 interfaces), all implemented HTTP/AI/Email adapters (`HttpAssessmentClient`, `HttpGoalClient`, `MockAIProvider`, `LoggingEmailGateway`), and the `/health` operational probe interface.

---

## 2. Updated Diagrams & Embedded Artifacts

### 2.1 Level 1 — Container Diagrams

All `@startuml` identifiers are preserved so regenerated PNGs overwrite the exact paths embedded in [`docs/PM1/report.md`](../../../PM1/report.md).

| Diagram | Source (`.puml`) | Rendered PNG | PM3 Changes |
| --- | --- | --- | --- |
| Full System Container Diagram | [`Aspirra-Container-Diagram.puml`](../../../PM1/Part%20A%20%E2%80%94%20Design/Container%20Diagrams/Aspirra-Container-Diagram.puml) | [`Aspirra-Container-Diagram.png`](../../../PM1/Part%20A%20%E2%80%94%20Design/Container%20Diagrams/Aspirra-Container-Diagram.png) | Marked 8 implemented `.NET 10 · /health` services vs 12 planned; added K8s/Docker label and `Prometheus & Grafana` (`IHealthCheck / /metrics`) |
| Split Overview (20 Services) | [`Container-Diagram-Overview.puml`](../../../PM1/Part%20A%20%E2%80%94%20Design/Container%20Diagrams/split/Container-Diagram-Overview.puml) | [`Container-Diagram-Overview.png`](../../../PM1/Part%20A%20%E2%80%94%20Design/Container%20Diagrams/split/Container-Diagram-Overview.png) | Highlighted 8 implemented `.NET 10` services; added `Prometheus` → `IPromQL` → `Grafana` → `Administrator (Ops)` |
| Split — Ahmed Mohamed Ahmed (FR-01..FR-04) | [`Container-Diagram-Ahmed.puml`](../../../PM1/Part%20A%20%E2%80%94%20Design/Container%20Diagrams/split/Container-Diagram-Ahmed.puml) | [`Container-Diagram-Ahmed.png`](../../../PM1/Part%20A%20%E2%80%94%20Design/Container%20Diagrams/split/Container-Diagram-Ahmed.png) | Marked all 4 owned services `[.NET 10 · /health]`; added `Prometheus & Grafana` probe port |
| Split — Yomna Mohamed Fekry (FR-05..FR-08) | [`Container-Diagram-Yomna.puml`](../../../PM1/Part%20A%20%E2%80%94%20Design/Container%20Diagrams/split/Container-Diagram-Yomna.puml) | [`Container-Diagram-Yomna.png`](../../../PM1/Part%20A%20%E2%80%94%20Design/Container%20Diagrams/split/Container-Diagram-Yomna.png) | Marked `Goal Planner` + peer providers `[.NET 10]` vs planned; added `Prometheus & Grafana` probe port |
| Split — Arwa Mohey Hamdy (FR-09..FR-12) | [`Container-Diagram-Arwa.puml`](../../../PM1/Part%20A%20%E2%80%94%20Design/Container%20Diagrams/split/Container-Diagram-Arwa.puml) | [`Container-Diagram-Arwa.png`](../../../PM1/Part%20A%20%E2%80%94%20Design/Container%20Diagrams/split/Container-Diagram-Arwa.png) | Marked `Skill Service` (`FR-10`) `[.NET 10 · /health]` + `Student` peer; added `Prometheus & Grafana` probe port |
| Split — Mostafa Khamis Abozead (FR-13..FR-16) | [`Container-Diagram-Mostafa.puml`](../../../PM1/Part%20A%20%E2%80%94%20Design/Container%20Diagrams/split/Container-Diagram-Mostafa.puml) | [`Container-Diagram-Mostafa.png`](../../../PM1/Part%20A%20%E2%80%94%20Design/Container%20Diagrams/split/Container-Diagram-Mostafa.png) | Marked `Habit Service` + `Student`/`Academic` peers `[.NET 10]`; added `Prometheus & Grafana` probe port |
| Split — Muhammed Hany Hamdy (FR-17..FR-20) | [`Container-Diagram-Muhammed.puml`](../../../PM1/Part%20A%20%E2%80%94%20Design/Container%20Diagrams/split/Container-Diagram-Muhammed.puml) | [`Container-Diagram-Muhammed.png`](../../../PM1/Part%20A%20%E2%80%94%20Design/Container%20Diagrams/split/Container-Diagram-Muhammed.png) | Marked `Notification Service` (`FR-18`) `[.NET 10 · /health]` + 4 `.NET 10` peers; added `Prometheus & Grafana` probe port |

#### Container Overview Preview

![Aspirra Container Diagram — PM3](../../../PM1/Part%20A%20%E2%80%94%20Design/Container%20Diagrams/Aspirra-Container-Diagram.png)

![Aspirra Container Overview — PM3](../../../PM1/Part%20A%20%E2%80%94%20Design/Container%20Diagrams/split/Container-Diagram-Overview.png)

### 2.2 Level 2 — Updated Component Diagrams (8 Implemented `.NET 10` Services)

The 12 planned component diagrams (`06`, `07`, `08`, `09`, `11`, `12`, `14`, `15`, `16`, `17`, `19`, `20`) remain unchanged in UML 2.x notation. All 8 implemented services (`src/Services/*`) are updated and synchronized:

| # | Service | Source (`.puml`) | Rendered PNG | Key Code Mapping (`src/Services/`) |
| --- | --- | --- | --- | --- |
| 01 | Student Service (FR-01) | [`01-student-service-component.puml`](../../../PM1/Part%20A%20%E2%80%94%20Design/Component%20Diagrams/01-student-service-component.puml) | [`student-service-component-diagram.png`](../../../PM1/Part%20A%20%E2%80%94%20Design/Component%20Diagrams/student-service-component-diagram.png) | `ProfilesController`, `HealthController` (`/health`), `StudentProfileService`, `ProfileRepository`, `StudentDbContext` |
| 02 | Academic Service (FR-02) | [`02-academic-service-component.puml`](../../../PM1/Part%20A%20%E2%80%94%20Design/Component%20Diagrams/02-academic-service-component.puml) | [`academic-service-component-diagram.png`](../../../PM1/Part%20A%20%E2%80%94%20Design/Component%20Diagrams/academic-service-component-diagram.png) | `GoalsController`, `HealthController` (`/health`), `GoalService`, `GoalRepository`, `AcademicDbContext` |
| 03 | Course Service (FR-03) | [`03-course-service-component.puml`](../../../PM1/Part%20A%20%E2%80%94%20Design/Component%20Diagrams/03-course-service-component.puml) | [`course-service-component-diagram.png`](../../../PM1/Part%20A%20%E2%80%94%20Design/Component%20Diagrams/course-service-component-diagram.png) | `CoursesController`, `Program.cs` (`/health`), `CourseService`, `HttpAssessmentClient`, `CourseRepository`, `CourseDbContext` |
| 04 | Assessment Service (FR-04) | [`04-assessment-service-component.puml`](../../../PM1/Part%20A%20%E2%80%94%20Design/Component%20Diagrams/04-assessment-service-component.puml) | [`assessment-service-component-diagram.png`](../../../PM1/Part%20A%20%E2%80%94%20Design/Component%20Diagrams/assessment-service-component-diagram.png) | 4 assessment controllers, `HealthController` (`/health`), `AssessmentService`, `EfAssessmentRepository`, `AssessmentDbContext` |
| 05 | Goal Planner Service (FR-05) | [`05-goal-planner-service-component.puml`](../../../PM1/Part%20A%20%E2%80%94%20Design/Component%20Diagrams/05-goal-planner-service-component.puml) | [`goal-planner-service-component-diagram.png`](../../../PM1/Part%20A%20%E2%80%94%20Design/Component%20Diagrams/goal-planner-service-component-diagram.png) | `PlansController`, `HealthController` (`/health`), `GoalPlannerService`, `HttpGoalClient`, `MockAIProvider`, `PlanDraftRepository`, `GoalPlannerDbContext` |
| 10 | Skill Service (FR-10) | [`10-skill-service-component.puml`](../../../PM1/Part%20A%20%E2%80%94%20Design/Component%20Diagrams/10-skill-service-component.puml) | [`skill-service-component-diagram.png`](../../../PM1/Part%20A%20%E2%80%94%20Design/Component%20Diagrams/skill-service-component-diagram.png) | `SkillsController`, `HealthController` (`/health`), `SkillService`, `SkillRepository`, `SkillDbContext` (`skill.Skills`) |
| 13 | Habit Service (FR-13) | [`13-habit-service-component.puml`](../../../PM1/Part%20A%20%E2%80%94%20Design/Component%20Diagrams/13-habit-service-component.puml) | [`habit-service-component-diagram.png`](../../../PM1/Part%20A%20%E2%80%94%20Design/Component%20Diagrams/habit-service-component-diagram.png) | `HabitsController`, `HealthController` (`/health`), `HabitService`, `HabitRepository`, `HabitDbContext` |
| 18 | Notification Service (FR-18) | [`18-notification-service-component.puml`](../../../PM1/Part%20A%20%E2%80%94%20Design/Component%20Diagrams/18-notification-service-component.puml) | [`notification-service-component-diagram.png`](../../../PM1/Part%20A%20%E2%80%94%20Design/Component%20Diagrams/notification-service-component-diagram.png) | `NotificationsController`, `HealthController` (`/health`), `NotificationService`, `HttpAssessmentClient`, `LoggingEmailGateway`, `NotificationRepository`, `NotificationDbContext` |

#### Key PM2→PM3 Component Previews (`SkillService` & `NotificationService`)

![Skill Service Component Diagram — PM3](../../../PM1/Part%20A%20%E2%80%94%20Design/Component%20Diagrams/skill-service-component-diagram.png)

![Notification Service Component Diagram — PM3](../../../PM1/Part%20A%20%E2%80%94%20Design/Component%20Diagrams/notification-service-component-diagram.png)

### 2.3 Interfaces Specification

- [`Interfaces.md`](../../../PM1/Part%20A%20%E2%80%94%20Design/Architecture%20Diagrams/Interfaces/Interfaces.md) — Updated `Notes` section with all 8 implemented `.NET 10` service interfaces, client/gateway implementations, and `/health` operational probe traceability.

---

## 3. 20-Service & 36-Dependency Invariant Verification

Every diagram (`Aspirra-Container-Diagram.puml`, the 6 `split/*.puml` files, all 20 `Component Diagrams/01..20-*.puml`, and `Interfaces.md`) preserves the exact **20 services**, **20 isolated PostgreSQL schemas**, and **36 cross-service / external domain dependencies** (`31` internal service-to-service + `4` `IAIProvider` + `1` `IEmailGateway`):

| # | FR | Service | Owner | Status | DB Schema | Provided Interface | Internal Deps | External Deps |
| --- | --- | --- | --- | --- | --- | --- | ---: | --- |
| 01 | FR-01 | Student Service | Ahmed | Implemented (`.NET 10`) | `student` | `IStudentProfile` | 0 | — |
| 02 | FR-02 | Academic Service | Ahmed | Implemented (`.NET 10`) | `academic` | `IGoal` | 0 | — |
| 03 | FR-03 | Course Service | Ahmed | Implemented (`.NET 10`) | `course` | `ICourse` | 1 (`IAssessment`) | — |
| 04 | FR-04 | Assessment Service | Ahmed | Implemented (`.NET 10`) | `assessment` | `IAssessment` | 0 | — |
| 05 | FR-05 | Goal Planner Service | Yomna | Implemented (`.NET 10`) | `goal_planner` | `IGoalPlanner` | 1 (`IGoal`) | `IAIProvider` (1) |
| 06 | FR-06 | Study Planner Service | Yomna | Planned | `study_planner` | `IStudyPlanner` | 2 (`ICourse`, `IScheduling`) | `IAIProvider` (1) |
| 07 | FR-07 | Scheduling Service | Yomna | Planned | `scheduling` | `IScheduling` | 3 (`IGoalPlanner`, `IAssessment`, `IStudentProfile`) | — |
| 08 | FR-08 | Adaptation Service | Yomna | Planned | `adaptation` | `IAdaptation` | 1 (`IScheduling`) | — |
| 09 | FR-09 | Career Service | Arwa | Planned | `career` | `ICareer` | 1 (`IStudentProfile`) | `IAIProvider` (1) |
| 10 | FR-10 | Skill Service | Arwa | Implemented (`.NET 10`) | `skill` | `ISkill` | 1 (`ICareer`, planned) | — |
| 11 | FR-11 | Portfolio Service | Arwa | Planned | `portfolio` | `IPortfolio` | 1 (`ISkill`) | — |
| 12 | FR-12 | Job Preparation Service | Arwa | Planned | `job_preparation` | `IJobPrep` | 0 | — |
| 13 | FR-13 | Habit Service | Mostafa | Implemented (`.NET 10`) | `habit` | `IHabit` | 0 | — |
| 14 | FR-14 | Analytics Service | Mostafa | Planned | `analytics` | `IAnalytics` | 2 (`IStudentProfile`, `IScheduling`) | — |
| 15 | FR-15 | Prediction Service | Mostafa | Planned | `prediction` | `IPrediction` | 1 (`IAnalytics`) | — |
| 16 | FR-16 | AI Coach Service | Mostafa | Planned | `ai_coach` | `ICoach` | 3 (`IGoal`, `IHabit`, `IAnalytics`) | `IAIProvider` (1) |
| 17 | FR-17 | Dashboard Service | Muhammed | Planned | `dashboard` | `IDashboard` | 6 (`IGoal`, `IScheduling`, `IAdaptation`, `IHabit`, `IAnalytics`, `ICareer`) | — |
| 18 | FR-18 | Notification Service | Muhammed | Implemented (`.NET 10`) | `notification` | `INotification` | 4 (`IAssessment` impl; `IScheduling`, `IHabit`, `IPrediction` planned) | `IEmailGateway` (1) |
| 19 | FR-19 | Study Group Service | Muhammed | Planned | `study_group` | `IStudyGroup` | 3 (`IStudentProfile`, `IGoal`, `IAnalytics`) | — |
| 20 | FR-20 | Administration Service | Muhammed | Planned | `administration` | `IAdministration` | 1 (`IStudentProfile`) | — |
| **Total** | **FR-01..20** | **20 Services** | **5 Owners** | **8 Impl / 12 Planned** | **20 Schemas** | **20 Provided** | **31 Internal** | **5 External (`4 AI + 1 Email`)** |

**Invariant check result:** `20` services · `20` isolated PostgreSQL schemas · `31` internal + `4` `IAIProvider` + `1` `IEmailGateway` = **`36` cross-service/external domain dependencies** · zero `C4_*` macros · all PNGs rendered via `~/.local/bin/plantuml` (`1.2026.10`) under `4096px`.
