# Aspirra — Student Success & Career Planner

**AI-powered university student planning, academic tracking, and career development platform**

Every student has big goals, but turning them into daily action is the hard part. Aspirra turns natural-language student goals (such as *"reach a 3.5 GPA"* or *"land a software internship"*) into structured, editable roadmaps of milestones, tasks, habits, and deadlines—while keeping the student in control with mandatory plan review and approval gates before any schedule change takes effect.

> **Course:** CSE454 — Advanced Software Engineering  
> **Institution:** Alamein International University (AIU), Faculty of Computer Science & Engineering  
> **Repository:** [AIU-SoftWave/Aspirra](https://github.com/AIU-SoftWave/Aspirra)  
> **Jira Board:** [Aspirra Project — SCRUM Board](https://aspirra.atlassian.net/jira/software/projects/SCRUM/boards/1)  
> **SonarCloud:** [AIU-SoftWave_Aspirra](https://sonarcloud.io/project/overview?id=AIU-SoftWave_Aspirra)  
> **Demo Video:** [Aspirra PM4 Final Demo](https://drive.google.com/file/d/1p4w3MSatJhG5-JhFRH67CFnzhN1RosYx/view?usp=sharing)

## Contents

- [Project Overview & Core Flow](#project-overview--core-flow)
- [Team Members & Owned Services](#team-members--owned-services)
- [Architecture & Design Diagrams](#architecture--design-diagrams)
- [Technology Stack](#technology-stack)
- [Repository Structure](#repository-structure)
- [How to Run the System](#how-to-run-the-system)
  - [Option A: Docker Compose](#option-a-docker-compose)
  - [Option B: Kubernetes on Minikube & Monitoring](#option-b-kubernetes-on-minikube--monitoring)
  - [Tests, Coverage & EF Core Migrations](#tests-coverage--ef-core-migrations)
- [CI/CD Pipeline & Stages](#cicd-pipeline--stages)
- [Final Sprint Burndown & Velocity (Sprints 1–3)](#final-sprint-burndown--velocity-sprints-13)
- [Quality Attributes & Related Work](#quality-attributes--related-work)
- [Deliverables, Traceability & Useful Links](#deliverables-traceability--useful-links)
- [License](#license)

University students often manage courses, assignments, exams, academic goals, personal habits, skill development, and career preparation using separate tools. This can make it difficult to prioritize tasks, create realistic schedules, track progress, and adapt when deadlines or workloads change.

## Project Overview & Core Flow

### Problem & Solution

Students rarely struggle from lack of ability—they struggle because deadlines sit in a calendar, tasks sit in a notes app, grades sit on a university portal, and career plans remain disconnected from daily study. Aspirra centralizes academic goals, courses, assessments, habits, skills, and deadline reminders into a modular architecture:

1. A student creates their profile and weekly availability (`student-service`).
2. The student defines an academic goal (`academic-service`) and requests an AI-generated roadmap (`goal-planner-service` via `IAIProvider`, with manual fallback if the AI provider is unavailable).
3. The student **reviews, edits, discards, or approves** the draft plan—nothing is finalized without explicit student approval.
4. During execution, the student tracks courses (`course-service`), assignments and exams (`assessment-service`), daily habits and streaks (`habit-service`), and technical/soft skills (`skill-service`).
5. `notification-service` checks upcoming assessment deadlines and dispatches reminders (`IEmailGateway`) with retry support until the academic goal is completed.

### Architecture Style

Aspirra is designed around **20 logical service boundaries** (each mapping 1:1 to a high-level functional requirement `FR-01`–`FR-20`), with **isolated PostgreSQL 16 schemas per service** and explicit provided/required interfaces (`Interfaces.md`). Across Sprints 1–3, **8 services are implemented end-to-end in `.NET 10`**, containerized, unit/integration-tested (`190/190` passing tests), deployed via Docker Compose and Kubernetes (Minikube), monitored with Prometheus and Grafana, and wired through CI/CD to AWS EC2; the remaining **12 services** carry complete UML 2.x Component, Class, ERD, and Dockerfile stubs.

---

## Team Members & Owned Services

Each of the five team members owns four services (`FR-01`–`FR-20`), matching the repository folders, UML diagrams, and Jira labels.

| University ID | Name | University Email | GitHub | Owned Services (`FR-01`–`FR-20`) |
| --- | --- | --- | --- | --- |
| `23101359` | **Ahmed Mohamed Ahmed** *(Team Leader)* | `ahmed.abdo.2024@aiu.edu.eg` | [`AbooSalh`](https://github.com/AbooSalh) | **`student-service`** (`FR-01`), **`academic-service`** (`FR-02`), **`course-service`** (`FR-03`), **`assessment-service`** (`FR-04`) |
| `23101506` | **Yomna Mohamed Fekry** | `yomna.hosney.2024@aiu.edu.eg` | [`yomnaElmenawy`](https://github.com/yomnaElmenawy) | **`goal-planner-service`** (`FR-05`), `study-planner-service` (`FR-06`), `scheduling-service` (`FR-07`), `adaptation-service` (`FR-08`) |
| `23101371` | **Arwa Mohey Hamdy** | `arwa.hamdy.2024@aiu.edu.eg` | [`ArwaMohey`](https://github.com/ArwaMohey) | `career-service` (`FR-09`), **`skill-service`** (`FR-10`), `portfolio-service` (`FR-11`), `job-preparation-service` (`FR-12`) |
| `23101484` | **Mostafa Khamis Abozead** | `mostafa.abozead.2024@aiu.edu.eg` | [`Mostafa-abozead`](https://github.com/Mostafa-abozead) | **`habit-service`** (`FR-13`), `analytics-service` (`FR-14`), `prediction-service` (`FR-15`), `ai-coach-service` (`FR-16`) |
| `23102359` | **Muhammed Hany Hamdy** | `mohamed.abuaaliyah.2024@aiu.edu.eg` | [`muhammedhanii`](https://github.com/muhammedhanii) | `dashboard-service` (`FR-17`), **`notification-service`** (`FR-18`), `study-group-service` (`FR-19`), `administration-service` (`FR-20`) |

> **Bold** services above are the **8 implemented `.NET 10` microservices**; the remaining **12 services** are **Planned** (designed with UML 2.x Component/Class/ERD diagrams, interface specifications, and Dockerfile stubs).

### 20-Service Implementation Matrix (8 Implemented `.NET 10` vs. 12 Planned)

| # | FR | Service | Owner | Status | Port | DB Schema | Provided Interface | Tests |
| --: | --- | --- | --- | --- | ---: | --- | --- | ---: |
| 01 | `FR-01` | `student-service` | Ahmed (`AbooSalh`) | **Implemented (`.NET 10`)** | `5011` | `student` | `IStudentProfile` | `14/14` |
| 02 | `FR-02` | `academic-service` | Ahmed (`AbooSalh`) | **Implemented (`.NET 10`)** | `5012` | `academic` | `IGoal` | `37/37` |
| 03 | `FR-03` | `course-service` | Ahmed (`AbooSalh`) | **Implemented (`.NET 10`)** | `5013` | `course` | `ICourse` | `10/10` |
| 04 | `FR-04` | `assessment-service` | Ahmed (`AbooSalh`) | **Implemented (`.NET 10`)** | `5014` | `assessment` | `IAssessment` | `11/11` |
| 05 | `FR-05` | `goal-planner-service` | Yomna (`yomnaElmenawy`) | **Implemented (`.NET 10`)** | `5015` | `goal_planner` | `IGoalPlanner` | `25/25` |
| 06 | `FR-06` | `study-planner-service` | Yomna (`yomnaElmenawy`) | Planned *(Design + Stub)* | — | `study_planner` | `IStudyPlanner` | — |
| 07 | `FR-07` | `scheduling-service` | Yomna (`yomnaElmenawy`) | Planned *(Design + Stub)* | — | `scheduling` | `IScheduling` | — |
| 08 | `FR-08` | `adaptation-service` | Yomna (`yomnaElmenawy`) | Planned *(Design + Stub)* | — | `adaptation` | `IAdaptation` | — |
| 09 | `FR-09` | `career-service` | Arwa (`ArwaMohey`) | Planned *(Design + Stub)* | — | `career` | `ICareer` | — |
| 10 | `FR-10` | `skill-service` | Arwa (`ArwaMohey`) | **Implemented (`.NET 10`)** | `5018` | `skill` | `ISkill` | `30/30` |
| 11 | `FR-11` | `portfolio-service` | Arwa (`ArwaMohey`) | Planned *(Design + Stub)* | — | `portfolio` | `IPortfolio` | — |
| 12 | `FR-12` | `job-preparation-service` | Arwa (`ArwaMohey`) | Planned *(Design + Stub)* | — | `job_preparation` | `IJobPrep` | — |
| 13 | `FR-13` | `habit-service` | Mostafa (`Mostafa-abozead`) | **Implemented (`.NET 10`)** | `5016` | `habit` | `IHabit` | `24/24` |
| 14 | `FR-14` | `analytics-service` | Mostafa (`Mostafa-abozead`) | Planned *(Design + Stub)* | — | `analytics` | `IAnalytics` | — |
| 15 | `FR-15` | `prediction-service` | Mostafa (`Mostafa-abozead`) | Planned *(Design + Stub)* | — | `prediction` | `IPrediction` | — |
| 16 | `FR-16` | `ai-coach-service` | Mostafa (`Mostafa-abozead`) | Planned *(Design + Stub)* | — | `ai_coach` | `ICoach` | — |
| 17 | `FR-17` | `dashboard-service` | Muhammed (`muhammedhanii`) | Planned *(Design + Stub)* | — | `dashboard` | `IDashboard` | — |
| 18 | `FR-18` | `notification-service` | Muhammed (`muhammedhanii`) | **Implemented (`.NET 10`)** | `5017` | `notification` | `INotification` | `37/37` |
| 19 | `FR-19` | `study-group-service` | Muhammed (`muhammedhanii`) | Planned *(Design + Stub)* | — | `study_group` | `IStudyGroup` | — |
| 20 | `FR-20` | `administration-service` | Muhammed (`muhammedhanii`) | Planned *(Design + Stub)* | — | `administration` | `IAdministration` | — |

---

## Architecture & Design Diagrams

All architecture and design diagrams use **native UML 2.x PlantUML notation** (`skinparam componentStyle uml2`, boundary `portin`/`portout` ports, provided lollipops, required sockets, and `-(0-` ball-and-socket connectors) rendered with PlantUML `1.2026.10`. The model maintains the invariant of **20 services**, **20 isolated PostgreSQL schemas**, and **36 domain dependencies** (`31` internal + `4` `IAIProvider` + `1` `IEmailGateway`), plus `GET /health` operational probes for Kubernetes and Prometheus.

### 1. Level 0 — System Context Diagram

![Aspirra System Context Diagram](docs/PM1/Part%20A%20%E2%80%94%20Design/Architecture%20Diagrams/System%20Context%20diagram.png)

### 2. Level 1 — Updated UML 2.x Container Diagram

Updated in PM3 to distinguish the **8 implemented `.NET 10 · /health` services** from the **12 planned services**, and to add the **Prometheus & Grafana** observability stack (`IHealthCheck / /metrics`, `IPromQL`, `IGrafana`). See [Container & Component Diagrams (PM3)](docs/PM3/Part%20A%20%E2%80%94%20Design/Container%20%26%20Component%20Diagrams/README.md) and [Interfaces Specification](docs/PM1/Part%20A%20%E2%80%94%20Design/Architecture%20Diagrams/Interfaces/Interfaces.md).

![Aspirra Container Diagram](docs/PM1/Part%20A%20%E2%80%94%20Design/Container%20Diagrams/Aspirra-Container-Diagram.png)

### 3. Activity Diagram — Main Goal-to-Schedule Business Flow

Models the end-to-end flow across `StudentService`, `AcademicService`, `GoalPlannerService` (`IAIProvider` + manual fallback + mandatory student edit/discard/approve gate), parallel milestone execution (`CourseService`, `AssessmentService`, `HabitService`, `SkillService`), `NotificationService` deadline reminders, and goal completion. See [Activity Diagram Traceability](docs/PM3/Part%20A%20%E2%80%94%20Design/Activity%20Diagrams/README.md).

![Aspirra Activity Diagram — Goal to Schedule](docs/PM3/Part%20A%20%E2%80%94%20Design/Activity%20Diagrams/01-goal-to-schedule-activity.png)

### 4. UML 2.x Deployment Diagram

Maps the Minikube cluster (`aspirra` and `monitoring` namespaces, `aspirra-db` with `1Gi` PVC, 8 `.NET 10` microservice deployments, Prometheus, Blackbox Exporter, and Grafana) alongside the GitHub Actions → GHCR → AWS EC2 production pipeline. See [Deployment Diagram Mapping](docs/PM3/Part%20A%20%E2%80%94%20Design/Deployment%20Diagrams/README.md).

![Aspirra UML 2.x Deployment Diagram](docs/PM3/Part%20A%20%E2%80%94%20Design/Deployment%20Diagrams/aspirra-deployment-diagram.png)

---

## Technology Stack

| Layer | Technology | Usage in Aspirra |
| --- | --- | --- |
| **Backend Services** | `.NET 10`, ASP.NET Core Web API (C#) | 8 implemented REST microservices + OpenAPI (`/openapi/v1.json`) & Scalar (`/scalar/v1`) |
| **Database & ORM** | `PostgreSQL 16`, Entity Framework Core 10 (`Npgsql`) | Schema-per-service data isolation (`student`, `academic`, `course`, `assessment`, `goal_planner`, `habit`, `notification`, `skill`) with auto-migrations |
| **Testing & Mocking** | `xUnit`, `Moq 4.20.72`, `coverlet.collector 6.0.4`, `JunitXml.TestLogger 6.1.0` | **190/190 passing tests** across 8 test projects + OpenCover XML & JUnit XML reports |
| **Code Quality** | `SonarCloud` (`dotnet-sonarscanner` `12.1.0`) | Automated quality gate (`AIU-SoftWave_Aspirra`, org `aboosalh`, `sonar.qualitygate.wait=true`) |
| **Containers** | `Docker` (multi-stage `.NET 10` images) & `Docker Compose` | Local dev (`docker-compose.yml`) and production GHCR stack (`docker-compose.prod.yml`) |
| **CI/CD** | `GitHub Actions` + `GHCR`, `Jenkins` | Automated build/test/Sonar/Buildx push + manual approval gate (`environment: production` / Jenkins `input`) |
| **Orchestration** | `Kubernetes` / `Minikube` (`v1.39.0`, K8s `v1.37.0`) | `k8s/` manifests: `Namespace`, `ConfigMap`, `Secret`, `PVC`, `ClusterIP` Services, `/health` probes, scaling & rollbacks |
| **Observability** | `Prometheus v2.55.1`, `Blackbox Exporter v0.25.0`, `Grafana v11.3.1` | `k8s/monitoring/`: HTTP `/health` probing, cAdvisor metrics, 9-panel dashboard, `AspirraServiceDown` alert rule |
| **Cloud Host** | `AWS EC2` (`t3.micro`, `devops/aws/provision-ec2.sh`) | Automated SSH/SCP deployment of `docker-compose.prod.yml` with post-deploy `/health` verification |
| **Design & PM** | `PlantUML 1.2026.10`, `Figma`, `Jira Scrum` | UML 2.x architecture/design diagrams, UI prototypes, Sprint 1–3 backlog & burndown tracking |

---

## Repository Structure

```text
Aspirra/
├── .github/
│   └── workflows/
│       └── ci.yml                          # GitHub Actions: test -> sonar & docker (GHCR) -> deploy-ec2 (manual approval)
├── devops/
│   ├── aws/
│   │   └── provision-ec2.sh                # Idempotent AWS EC2 t3.micro provisioning + Docker Engine bootstrap
│   └── jenkins/
│       ├── Dockerfile                      # Jenkins LTS + .NET 10 SDK + JDK 21 + dotnet-sonarscanner image
│       ├── docker-compose.yml              # Local Jenkins controller setup
│       └── README.md                       # Jenkins setup & credential documentation
├── docs/
│   ├── api/
│   │   └── README.md                       # Interactive OpenAPI/Scalar guide & end-to-end API flow
│   ├── proposal/                           # Proposal deliverables (01-A1 .. 13-D13), Figma screens, proposal.md/.pdf
│   ├── PM1/                                # Level 0 Context, Level 1 Container (+ split/), 20 Component/Class/ERD, report.md/.pdf
│   ├── PM2/                                # PM2 Class, Object, Sequence, Collaboration, State diagrams, DevOps, report.md/.pdf
│   ├── PM3/                                # Activity & Deployment diagrams, K8s/Prometheus/EC2 guides, Sprint 1-3 charts, Traceability
│   └── PM4/                                # Final delivery milestone documents
├── k8s/
│   ├── monitoring/
│   │   ├── namespace.yaml                  # monitoring namespace
│   │   ├── blackbox-exporter.yaml          # HTTP /health prober (http_2xx)
│   │   ├── prometheus-config.yaml          # 6 scrape jobs + AspirraServiceDown / AspirraScrapeTargetDown alerts
│   │   ├── prometheus-deployment.yaml      # RBAC + Prometheus server (NodePort 30090)
│   │   └── grafana.yaml                    # Auto-provisioned Prometheus datasource + 9-panel dashboard (NodePort 30300)
│   ├── services/                           # 8 ClusterIP Services + Deployments with /health readiness & liveness probes
│   ├── namespace.yaml                      # aspirra namespace
│   ├── configmap.yaml                      # Non-sensitive runtime config & internal service URLs
│   ├── secret.example.yaml                 # Secret template (k8s/secret.yaml is gitignored)
│   └── postgres.yaml                       # PostgreSQL 16 Deployment, 1Gi PVC, ClusterIP Service (:5432)
├── src/
│   └── Services/
│       ├── StudentService/                 # Implemented (.NET 10, port 5011, schema: student)
│       ├── AcademicService/                # Implemented (.NET 10, port 5012, schema: academic)
│       ├── CourseService/                  # Implemented (.NET 10, port 5013, schema: course)
│       ├── AssessmentService/              # Implemented (.NET 10, port 5014, schema: assessment)
│       ├── GoalPlannerService/             # Implemented (.NET 10, port 5015, schema: goal_planner)
│       ├── HabitService/                   # Implemented (.NET 10, port 5016, schema: habit)
│       ├── NotificationService/            # Implemented (.NET 10, port 5017, schema: notification)
│       ├── SkillService/                   # Implemented (.NET 10, port 5018, schema: skill)
│       └── <12 Planned Services>/          # Dockerfile stubs (StudyPlanner, Scheduling, Adaptation, Career, Portfolio,
│                                           # JobPreparation, Analytics, Prediction, AICoach, Dashboard, StudyGroup, Administration)
├── tests/                                  # 8 xUnit + Moq + Coverlet test projects (190/190 passing tests)
├── .env.example                            # Environment variable template
├── .gitignore                              # Ignores bin/, obj/, artifacts/, .env, k8s/secret.yaml
├── AGENTS.md                               # Project conventions, ownership, Jira, and CI/CD guardrails
├── Aspirra.slnx                            # .NET 10 solution linking all 8 service + 8 test projects
├── CONTRIBUTING.md                         # Branching and pull-request workflow
├── Jenkinsfile                             # Jenkins CI/CD pipeline with Manual Approval & AWS EC2 deploy
├── coverlet.runsettings                    # OpenCover coverage collection settings
├── docker-compose.yml                      # Local full-stack build & run (postgres:16 + 8 services)
├── docker-compose.prod.yml                 # Production GHCR image stack for AWS EC2
├── sonar-project.properties                # SonarCloud configuration (AIU-SoftWave_Aspirra)
└── README.md
```

---

## How to Run the System

**Prerequisites:**
- Docker & Docker Compose v2
- `.NET 10 SDK` (for running tests or EF migrations locally)
- `Minikube` + `kubectl` (for Option B)

## Development Workflow

### Option A: Docker Compose

#### 1. Configure environment variables and start the stack

```bash
cp .env.example .env
docker compose up -d --build
```

Docker Compose starts `aspirra-db` (`postgres:16` on port `5432`) and builds all **8 implemented `.NET 10` services**. Each service automatically applies its EF Core migrations on startup in its own isolated PostgreSQL schema.

> **Production images:** To run pre-built GHCR images instead of building locally, use `docker compose -f docker-compose.prod.yml up -d`.

#### 2. Verify service health and explore APIs

| Service | Port | Health Endpoint | Scalar Interactive UI *(Dev)* | OpenAPI JSON *(Dev)* |
| --- | ---: | --- | --- | --- |
| `student-service` | `5011` | `http://localhost:5011/health` | `http://localhost:5011/scalar/v1` | `http://localhost:5011/openapi/v1.json` |
| `academic-service` | `5012` | `http://localhost:5012/health` | `http://localhost:5012/scalar/v1` | `http://localhost:5012/openapi/v1.json` |
| `course-service` | `5013` | `http://localhost:5013/health` | `http://localhost:5013/scalar/v1` | `http://localhost:5013/openapi/v1.json` |
| `assessment-service` | `5014` | `http://localhost:5014/health` | `http://localhost:5014/scalar/v1` | `http://localhost:5014/openapi/v1.json` |
| `goal-planner-service` | `5015` | `http://localhost:5015/health` | `http://localhost:5015/scalar/v1` | `http://localhost:5015/openapi/v1.json` |
| `habit-service` | `5016` | `http://localhost:5016/health` | `http://localhost:5016/scalar/v1` | `http://localhost:5016/openapi/v1.json` |
| `notification-service` | `5017` | `http://localhost:5017/health` | `http://localhost:5017/scalar/v1` | `http://localhost:5017/openapi/v1.json` |
| `skill-service` | `5018` | `http://localhost:5018/health` | `http://localhost:5018/scalar/v1` | `http://localhost:5018/openapi/v1.json` |

Quick health check across all 8 services:

```bash
for port in 5011 5012 5013 5014 5015 5016 5017 5018; do
  echo -n "Port $port: "
  curl -sS "http://localhost:${port}/health"
  echo ""
done
```

For sample payloads and an end-to-end API walkthrough, see [API Documentation](docs/api/README.md).

#### 3. Stop the Compose stack

```bash
docker compose down        # add -v to reset the PostgreSQL volume
```

---

### Option B: Kubernetes on Minikube & Monitoring

Full operational evidence and outputs are documented in [Kubernetes & Minikube Operations](docs/PM3/Part%20B%20%E2%80%94%20DevOps/kubernetes-minikube.md) and [Prometheus & Grafana Monitoring](docs/PM3/Part%20B%20%E2%80%94%20DevOps/prometheus-grafana.md).

#### 1. Start Minikube and load service images

```bash
minikube start

docker build -t aspirra/student-service:v1.0 src/Services/StudentService
docker build -t aspirra/academic-service:v1.0 src/Services/AcademicService
docker build -t aspirra/course-service:v1.0 src/Services/CourseService
docker build -t aspirra/assessment-service:v1.0 src/Services/AssessmentService
docker build -t aspirra/goal-planner-service:v1.0 src/Services/GoalPlannerService
docker build -t aspirra/habit-service:v1.0 src/Services/HabitService
docker build -t aspirra/notification-service:v1.0 src/Services/NotificationService
docker build -t aspirra/skill-service:v1.0 src/Services/SkillService

for img in postgres:16 \
  aspirra/student-service:v1.0 aspirra/academic-service:v1.0 \
  aspirra/course-service:v1.0 aspirra/assessment-service:v1.0 \
  aspirra/goal-planner-service:v1.0 aspirra/habit-service:v1.0 \
  aspirra/notification-service:v1.0 aspirra/skill-service:v1.0; do
  minikube image load "$img"
done
```

#### 2. Apply namespace, ConfigMap, imperative Secret, PostgreSQL & services

```bash
kubectl apply -f k8s/namespace.yaml
kubectl apply -f k8s/configmap.yaml

# Create the cluster Secret imperatively (never commit real credentials; see k8s/secret.example.yaml)
kubectl create secret generic aspirra-secrets -n aspirra \
  --from-literal=POSTGRES_USER=aspirra_user \
  --from-literal=POSTGRES_PASSWORD='<local-password>' \
  --from-literal='ConnectionStrings__Default=Host=aspirra-db;Port=5432;Database=aspirra;Username=aspirra_user;Password=<local-password>'

kubectl apply -f k8s/postgres.yaml
kubectl apply -f k8s/services/

kubectl get pods,svc,deployments -n aspirra
```

#### 3. Deploy Prometheus, Blackbox Exporter & Grafana (`monitoring` namespace)

```bash
kubectl apply -f k8s/monitoring/namespace.yaml
kubectl apply -f k8s/monitoring/
kubectl rollout status deployment/blackbox-exporter deployment/prometheus deployment/grafana -n monitoring --timeout=180s
```

#### 4. Access services & dashboards via `port-forward`

```bash
# Example: forward Academic Service to localhost:18082 and check /health
kubectl port-forward svc/academic-service 18082:8080 -n aspirra
curl -sS http://127.0.0.1:18082/health

# Access Prometheus (http://127.0.0.1:9090) and Grafana (http://127.0.0.1:3000)
kubectl port-forward svc/prometheus 9090:9090 -n monitoring --address 127.0.0.1
kubectl port-forward svc/grafana 3000:3000 -n monitoring --address 127.0.0.1
```

#### 5. Scaling, rolling update & rollback operations

```bash
# Scale a deployment up and back down
kubectl scale deployment/academic-service --replicas=3 -n aspirra
kubectl rollout status deployment/academic-service -n aspirra
kubectl scale deployment/academic-service --replicas=1 -n aspirra

# Rolling update to v1.1
docker tag aspirra/academic-service:v1.0 aspirra/academic-service:v1.1
minikube image load aspirra/academic-service:v1.1
kubectl set image deployment/academic-service academic-service=aspirra/academic-service:v1.1 -n aspirra
kubectl rollout status deployment/academic-service -n aspirra

# Rollback to v1.0
kubectl rollout undo deployment/academic-service -n aspirra
kubectl rollout history deployment/academic-service -n aspirra
```

---

### Tests, Coverage & EF Core Migrations

Run the full automated test suite (**190/190 tests** across all 8 test projects) with OpenCover coverage:

```bash
dotnet test Aspirra.slnx -c Release \
  --settings coverlet.runsettings \
  --collect:"XPlat Code Coverage" \
  --results-directory artifacts/coverage
```

Add an EF Core migration for a service:

```bash
dotnet ef migrations add <MigrationName> \
  --project src/Services/<Service>/<Service>.csproj \
  --startup-project src/Services/<Service>/<Service>.csproj \
  --output-dir Data/Migrations
```

---

## CI/CD Pipeline & Stages

Aspirra automates continuous integration, static analysis, container publishing, and gated cloud deployment across **GitHub Actions** ([`.github/workflows/ci.yml`](.github/workflows/ci.yml)) and **Jenkins** ([`Jenkinsfile`](Jenkinsfile)). See [AWS EC2 Deployment Guide](docs/PM3/Part%20B%20%E2%80%94%20DevOps/aws-ec2-deployment.md) and [`devops/jenkins/README.md`](devops/jenkins/README.md).

```mermaid
flowchart LR
    A["Push / PR to develop or main"] --> B["1. Restore, Build & Test (190/190 + OpenCover)"]
    B --> C["2. SonarCloud Quality Gate (AIU-SoftWave_Aspirra)"]
    B --> D["3. Docker Buildx & Push 8 Images to GHCR"]
    C --> E{"4. Manual Approval Gate (environment: production)"}
    D --> E
    E -- "Approved (push to main/develop)" --> F["5. SSH Deploy docker-compose.prod.yml to AWS EC2"]
    F --> G["6. Verify HTTP 200 /health (Ports 5011-5018)"]
```

### GitHub Actions Stages (`.github/workflows/ci.yml`)

| Stage / Job | Trigger / Condition | Actions & Verification |
| --- | --- | --- |
| **1. `test`** | Every `push` and `pull_request` on `develop` / `main` | `dotnet restore Aspirra.slnx` → `dotnet build -c Release` → `dotnet test` (`190/190` passed across 8 test projects) with `coverlet.runsettings` OpenCover output → uploads `test-coverage` artifact |
| **2. `sonar`** | `needs: test` (when `SONAR_TOKEN` is set) | Downloads coverage → installs JDK 21 & `dotnet-sonarscanner` → runs SonarCloud analysis (`/k:"AIU-SoftWave_Aspirra"`, `/o:"aboosalh"`, `/d:sonar.qualitygate.wait=true`) |
| **3. `docker`** | `needs: test` (8-service matrix) | Uses Docker Buildx to build all 8 `.NET 10` services and pushes `:latest` and `:<sha>` tags to `ghcr.io/aiu-softwave/aspirra/<service>` on non-PR pushes |
| **4. `deploy-ec2`** | `needs: [test, sonar, docker]`, `push` to `main`/`develop`, `environment: production` (**Manual Approval**) | Pauses for Required Reviewer approval → copies `docker-compose.prod.yml` to AWS EC2 (`~/aspirra/`) via SSH/SCP → pulls GHCR images and starts containers → verifies HTTP `200` on `/health` for ports `5011`–`5018` |

### Jenkins Pipeline Stages (`Jenkinsfile`)

Runs inside the custom `.NET 10` + `dotnet-sonarscanner` Jenkins controller (`devops/jenkins/Dockerfile`):

1. **Checkout** (`checkout scm`)
2. **Restore** (`dotnet restore Aspirra.slnx`)
3. **Build** (`dotnet build Aspirra.slnx --no-restore --configuration Release`)
4. **Test** (`dotnet test` with OpenCover coverage + JUnit XML publication)
5. **SonarQube** (`dotnet sonarscanner` begin/build/end with `sonar-token` credential and quality gate wait)
6. **Archive** (archives `artifacts/coverage/**` and `artifacts/junit/**`)
7. **Manual Approval** (`input message: 'Approve deployment to AWS EC2?'` with 30-minute timeout on `main`/`develop`)
8. **Deploy to AWS EC2** (uses `ec2-host`, `ec2-user`, `ec2-ssh-key` credentials to deploy `docker-compose.prod.yml` and verify `/health` on ports `5011`–`5018`)

---

## Final Sprint Burndown & Velocity (Sprints 1–3)

Tracked in Jira Scrum ([Board `1`](https://aspirra.atlassian.net/jira/software/projects/SCRUM/boards/1)) against the proposal capacity baseline (`5 developers × 10 working days = 50 SP/sprint`, `73` product stories / `225 SP` total backlog). Full data, Jira reconciliation, and regeneration script are in [Part C — Project Management](docs/PM3/Part%20C%20%E2%80%94%20Project%20Management/README.md).

### Sprint Velocity & Commitment Summary

| Sprint | Jira ID | Focus | Dates | State | Items | Planned (SP) | Completed (SP) | Velocity | Commitment Error |
| --- | --- | --- | --- | --- | --- | ---: | ---: | --- | ---: |
| **Sprint 1 — Foundation** | `1` / `6` | Core academic foundation, 6 `.NET 10` services, Docker Compose, CI | `2026-10-22` → `2026-11-04` *(closed `2026-10-28`)* | Closed | 16 stories (`SCRUM-101`–`144`) | `46` | `46` | `46 SP/sprint` (`92.0%` of 50 SP) | `0.0%` |
| **Sprint 2 — Design & DevOps** | `39` | PM2 UML design sets, `SkillService` & `NotificationService`, Moq coverage (`190/190`), SonarCloud, Jenkins | `2026-11-12` → `2026-11-28` | Active *(close-out `2026-11-28`)* | 15 tasks (`SCRUM-175`–`189`) | `48` | `48` | `48 SP/sprint` (`96.0%` of 50 SP) | `0.0%` |
| **Sprint 3 — Design, DevOps & Final Delivery** | `72` | PM3 design & DevOps (`33 SP`) + PM4 final delivery (`15 SP`: `v1.0.0`, README, demo video) | `2026-11-29` → `2026-12-19` *(snapshot `2026-12-15`)* | Active | 16 tasks (`SCRUM-192`–`207`) | `48` | `0` *(19 SP In Progress)* | Target: `48 SP` | `-100.0%` mid-sprint *(target `0.0%`)* |
| **Total (Sprints 1–3)** | `1/6`, `39`, `72` | **Product increment + PM2 + PM3/PM4 delivery** | **`2026-10-22` → `2026-12-19`** | — | **47 items** | **`142`** | **`94`** *(48 active)* | **`47.0 SP/sprint` avg (S1–S2)** | **`-2.1%` vs. C9 cumulative (`145 SP`)** |

### Sprint Burndown Charts (Planned vs. Actual)

| Sprint 1 — Foundation | Sprint 2 — Design & DevOps |
| :---: | :---: |
| ![Sprint 1 Burndown](docs/PM3/Part%20C%20%E2%80%94%20Project%20Management/charts/sprint-1-burndown.png) | ![Sprint 2 Burndown](docs/PM3/Part%20C%20%E2%80%94%20Project%20Management/charts/sprint-2-burndown.png) |

| Sprint 3 — Design, DevOps & Final Delivery | Whole-Project Estimation Error Over Time |
| :---: | :---: |
| ![Sprint 3 Burndown](docs/PM3/Part%20C%20%E2%80%94%20Project%20Management/charts/sprint-3-burndown.png) | ![Estimation Error Over Time](docs/PM3/Part%20C%20%E2%80%94%20Project%20Management/charts/estimation-error-over-time.png) |

---

## Quality Attributes & Related Work

### Measurable Non-Functional Requirements (`NFR-01`–`NFR-04`)

| Category | Target Requirement | Verification |
| --- | --- | --- |
| **Performance** | Non-AI API endpoints respond within `500 ms` for 95% of ordinary requests under test load. | Monitored via Prometheus Blackbox `probe_duration_seconds` on `/health` |
| **Reliability** | Failed AI-provider (`IAIProvider`) or email (`IEmailGateway`) calls never lose previously saved student data and support retry/manual fallback. | Verified in `GoalPlannerService.Tests` (`503 AI_UNAVAILABLE`) and `NotificationService.Tests` (`Pending -> Failed -> Sent`) |
| **Availability / Observability** | Kubernetes readiness/liveness probes restart unhealthy containers automatically; Prometheus alerts fire within `30s` if any `/health` probe fails. | Verified in Minikube (`AspirraServiceDown` alert live-fired & auto-cleared) |
| **Maintainability** | New code maintains `>= 80%` coverage and `A` reliability/security/maintainability ratings. | Enforced by SonarCloud Quality Gate (`AIU-SoftWave_Aspirra`) |

### Comparison with Related Systems

| Capability | Shovel | MyStudyLife | StudntX | Reclaim.ai | **Aspirra** |
| --- | :---: | :---: | :---: | :---: | :---: |
| Natural-language goal to editable roadmap (milestones, tasks, habits) | Short-term tasks | No | Partial | No | **Yes** |
| Course, assignment, and exam tracking | Yes | Yes | Yes | No | **Yes** |
| Mandatory student review/approval before plan changes | No | No | No | Partial | **Yes** |
| Habit tracking with streaks + deadline reminders | Yes | Reminders only | Yes | Partial | **Yes** |
| Career roadmap, skill tracking & portfolio linkage | No | No | No | No | **Yes** |
| Early warning & adaptive replanning | No | No | No | No | **Yes** |

---

## Deliverables, Traceability & Useful Links

- **Project Management & Issue Tracking:**
  - [Jira Scrum Board (`SCRUM`, Board `1`)](https://aspirra.atlassian.net/jira/software/projects/SCRUM/boards/1)
  - [Jira Sprint Reports & Burndown](https://aspirra.atlassian.net/jira/software/projects/SCRUM/boards/1/reports)
  - [SonarCloud Quality Dashboard (`AIU-SoftWave_Aspirra`)](https://sonarcloud.io/project/overview?id=AIU-SoftWave_Aspirra)
- **Demo Video:**
  - [Aspirra PM4 Final Demo](https://drive.google.com/file/d/1p4w3MSatJhG5-JhFRH67CFnzhN1RosYx/view?usp=sharing)
- **Milestone Reports & Documentation:**
  - **Proposal:** [`docs/proposal/proposal.md`](docs/proposal/proposal.md) · [`docs/proposal/proposal.pdf`](docs/proposal/proposal.pdf)
  - **PM1 (Architecture, Component/Class/ERD, Sprint 1):** [`docs/PM1/report.md`](docs/PM1/report.md) · [`docs/PM1/report.pdf`](docs/PM1/report.pdf)
  - **PM2 (Scenario UML Diagrams, Moq, SonarCloud, Jenkins):** [`docs/PM2/report.md`](docs/PM2/report.md) · [`docs/PM2/report.pdf`](docs/PM2/report.pdf)
  - **PM3 (Design, DevOps, Project Management & Traceability):**
    - [Activity Diagram (`PM3-01`)](docs/PM3/Part%20A%20%E2%80%94%20Design/Activity%20Diagrams/README.md) · [Container & Component Diagrams (`PM3-02`)](docs/PM3/Part%20A%20%E2%80%94%20Design/Container%20%26%20Component%20Diagrams/README.md) · [Deployment Diagram (`PM3-03`)](docs/PM3/Part%20A%20%E2%80%94%20Design/Deployment%20Diagrams/README.md)
    - [Kubernetes & Minikube (`PM3-04`)](docs/PM3/Part%20B%20%E2%80%94%20DevOps/kubernetes-minikube.md) · [Prometheus & Grafana (`PM3-05`)](docs/PM3/Part%20B%20%E2%80%94%20DevOps/prometheus-grafana.md) · [AWS EC2 Deployment (`PM3-06`)](docs/PM3/Part%20B%20%E2%80%94%20DevOps/aws-ec2-deployment.md)
    - [Sprint Burndown & Estimation Error (`PM3-07`)](docs/PM3/Part%20C%20%E2%80%94%20Project%20Management/README.md) · [Design-to-Code Traceability Matrix (`PM3-09`)](docs/PM3/Part%20D%20%E2%80%94%20Traceability/README.md)
  - **API & Contributing:** [`docs/api/README.md`](docs/api/README.md) · [`CONTRIBUTING.md`](CONTRIBUTING.md)

---

## License

Academic course project for CSE454 — Advanced Software Engineering at Alamein International University. No external open-source license has been selected yet.
