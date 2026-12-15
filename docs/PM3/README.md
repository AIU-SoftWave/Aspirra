# PM3 Submission Index — Aspirra

This directory contains the CSE454 Project Milestone 3 (PM3) deliverable set for **Aspirra — Student Success & Career Planner**: updated UML 2.x architecture and behavioral design diagrams, Kubernetes & Minikube operations, Prometheus & Grafana observability, AWS EC2 deployment automation, Sprint 1–3 project-management analytics, end-to-end traceability, and the consolidated report.

- **Snapshot date:** 2026-12-15 (milestone due 2026-12-18)
- **Jira epic:** [`SCRUM-190` — PM3 — Software Design & DevOps](https://aspirra.atlassian.net/browse/SCRUM-190) (`33 SP`, 9 tasks)
- **GitHub parent issue:** [`#93` — PM3 — Software Design & DevOps](https://github.com/AIU-SoftWave/Aspirra/issues/93)
- **Sprint:** `Sprint 3 — Design, DevOps & Final Delivery` (`id 72`, `2026-11-29` → `2026-12-19`, `48 SP` total across Epics `SCRUM-190` & `SCRUM-191`)
- **Consolidated report:** [`report.md`](report.md) · [`report.pdf`](report.pdf)

---

## Status Summary

| Item | Value |
| --- | --- |
| Jira epic | `SCRUM-190` (`33 SP`) |
| Jira sprint | Sprint 3 (`id 72`, `2026-11-29` → `2026-12-19`, Active) |
| GitHub parent | `#93` |
| GitHub sub-issues | `#84`–`#92` (`9 / 9` deliverables implemented on `feature/pm3-design-devops` + `feature/92-pm3-08-report-pdf`) |
| Test verification | `dotnet test Aspirra.slnx -c Release`: **188 passed, 0 failed, 0 skipped** across 8 test projects |
| Traceability audit | `301` verified repository paths, `0` broken paths, `0` empty matrix cells |
| Live AWS EC2 note | CI/CD pipelines, `docker-compose.prod.yml`, and `provision-ec2.sh` implemented; live EC2 run pending AWS credentials & GitHub `production` secrets |

---

## Deliverables & Sub-Issue Map (`#84`–`#93`)

| ID | Jira | GitHub | Owner | SP | Deliverable & Primary Artifacts | Status |
| --- | --- | --- | --- | ---: | --- | --- |
| `PM3-00` | [`SCRUM-190`](https://aspirra.atlassian.net/browse/SCRUM-190) | [`#93`](https://github.com/AIU-SoftWave/Aspirra/issues/93) | Ahmed (Lead) | — | PM3 milestone parent & integration | Active |
| `PM3-01` | [`SCRUM-192`](https://aspirra.atlassian.net/browse/SCRUM-192) | [`#84`](https://github.com/AIU-SoftWave/Aspirra/issues/84) | Yomna | 3 | UML Activity diagram for main goal-to-schedule flow ([`01-goal-to-schedule-activity.png`](Part%20A%20%E2%80%94%20Design/Activity%20Diagrams/01-goal-to-schedule-activity.png)) | Merged (`8029966`) |
| `PM3-02` | [`SCRUM-193`](https://aspirra.atlassian.net/browse/SCRUM-193) | [`#85`](https://github.com/AIU-SoftWave/Aspirra/issues/85) | Yomna | 5 | Updated UML 2.x Container (full + 6 split) & 20 Component diagrams ([`Container & Component Diagrams/README.md`](Part%20A%20%E2%80%94%20Design/Container%20%26%20Component%20Diagrams/README.md)) | Merged (`fbe9799`) |
| `PM3-03` | [`SCRUM-194`](https://aspirra.atlassian.net/browse/SCRUM-194) | [`#89`](https://github.com/AIU-SoftWave/Aspirra/issues/89) | Muhammed | 3 | UML 2.x Deployment diagram synced with K8s, monitoring & EC2 ([`aspirra-deployment-diagram.png`](Part%20A%20%E2%80%94%20Design/Deployment%20Diagrams/aspirra-deployment-diagram.png)) | Merged (`ff2c3c2`, `39c1d5c`) |
| `PM3-04` | [`SCRUM-195`](https://aspirra.atlassian.net/browse/SCRUM-195) | [`#86`](https://github.com/AIU-SoftWave/Aspirra/issues/86) | Ahmed | 5 | Kubernetes manifests (`k8s/`) & Minikube scaling/rolling-update/rollback ([`kubernetes-minikube.md`](Part%20B%20%E2%80%94%20DevOps/kubernetes-minikube.md)) | Merged (`7d67703`) |
| `PM3-05` | [`SCRUM-196`](https://aspirra.atlassian.net/browse/SCRUM-196) | [`#90`](https://github.com/AIU-SoftWave/Aspirra/issues/90) | Mostafa | 5 | Prometheus & Grafana monitoring (`k8s/monitoring/`) + `AspirraServiceDown` alert ([`prometheus-grafana.md`](Part%20B%20%E2%80%94%20DevOps/prometheus-grafana.md)) | Merged (`cefd230`) |
| `PM3-06` | [`SCRUM-197`](https://aspirra.atlassian.net/browse/SCRUM-197) | [`#87`](https://github.com/AIU-SoftWave/Aspirra/issues/87) | Ahmed | 3 | AWS EC2 automated deployment with manual approval gate ([`aws-ec2-deployment.md`](Part%20B%20%E2%80%94%20DevOps/aws-ec2-deployment.md)) | Merged (`5816a10`) |
| `PM3-07` | [`SCRUM-198`](https://aspirra.atlassian.net/browse/SCRUM-198) | [`#88`](https://github.com/AIU-SoftWave/Aspirra/issues/88) | Arwa | 3 | Sprint 1–3 table, Jira Sprint 3 board, burndown & estimation error charts ([`Part C — Project Management/README.md`](Part%20C%20%E2%80%94%20Project%20Management/README.md)) | Merged (`80c83b8`) |
| `PM3-08` | [`SCRUM-199`](https://aspirra.atlassian.net/browse/SCRUM-199) | [`#92`](https://github.com/AIU-SoftWave/Aspirra/issues/92) | Ahmed | 3 | Final SWE report, audited A4 PDF, and submission index ([`report.md`](report.md), [`report.pdf`](report.pdf)) | Current branch |
| `PM3-09` | [`SCRUM-200`](https://aspirra.atlassian.net/browse/SCRUM-200) | [`#91`](https://github.com/AIU-SoftWave/Aspirra/issues/91) | Muhammed | 3 | Design → Code / Tests / K8s / Monitoring / CI/CD / Jira traceability ([`Part D — Traceability/README.md`](Part%20D%20%E2%80%94%20Traceability/README.md)) | Merged (`f8cc4df`) |

---

## Team Responsibilities

| Member | GitHub | PM3 Owned Deliverables | Owned Services |
| --- | --- | --- | --- |
| Ahmed Mohamed Ahmed (Team Leader) | `AbooSalh` | `PM3-04` (`#86` K8s/Minikube), `PM3-06` (`#87` AWS EC2 pipeline), `PM3-08` (`#92` Final Report & PDF) | Student, Academic, Course, Assessment |
| Yomna Mohamed Fekry | `YomnaElmenawy` | `PM3-01` (`#84` Activity Diagram), `PM3-02` (`#85` Container & Component Diagrams) | Goal Planner, Study Planner, Scheduling, Adaptation |
| Arwa Mohey Hamdy | `ArwaMohey` | `PM3-07` (`#88` Sprint metrics, burndown & estimation error charts) | Career, Skill, Portfolio, Job Preparation |
| Mostafa Khamis Abozead | `Mostafa-abozead` | `PM3-05` (`#90` Prometheus & Grafana dashboard and `AspirraServiceDown` alert) | Habit, Analytics, Prediction, AI Coach |
| Muhammed Hany Hamdy | `muhammedhanii` | `PM3-03` (`#89` Deployment Diagram), `PM3-09` (`#91` Design → Code Traceability Matrix) | Dashboard, Notification, Study Group, Administration |

---

## Directory Map

| Path | Contents |
| --- | --- |
| [`report.md`](report.md) | Consolidated CSE454 PM3 report source |
| [`report.pdf`](report.pdf) | Print-ready A4 PDF generated via Playwright Chromium and verified with `audit_pdf.py` |
| [`Part A — Design/Activity Diagrams/`](Part%20A%20%E2%80%94%20Design/Activity%20Diagrams/) | End-to-end goal-to-schedule UML Activity diagram (`.puml` / `.png`) & code traceability |
| [`Part A — Design/Container & Component Diagrams/`](Part%20A%20%E2%80%94%20Design/Container%20%26%20Component%20Diagrams/) | Index of updated UML 2.x Container (full + 6 split) and 20 Component diagrams in `docs/PM1/` |
| [`Part A — Design/Deployment Diagrams/`](Part%20A%20%E2%80%94%20Design/Deployment%20Diagrams/) | UML 2.x Deployment diagram (`.puml` / `.png`) & 1:1 manifest correspondence |
| [`Part B — DevOps/kubernetes-minikube.md`](Part%20B%20%E2%80%94%20DevOps/kubernetes-minikube.md) | Kubernetes manifests & live Minikube `v1.39.0` scaling, rolling update, and rollback evidence |
| [`Part B — DevOps/prometheus-grafana.md`](Part%20B%20%E2%80%94%20DevOps/prometheus-grafana.md) | Prometheus & Grafana setup, `AspirraServiceDown` alert rule, and 4 live Minikube screenshots |
| [`Part B — DevOps/aws-ec2-deployment.md`](Part%20B%20%E2%80%94%20DevOps/aws-ec2-deployment.md) | GitHub Actions, Jenkins, `docker-compose.prod.yml`, and EC2 provisioning guide |
| [`Part C — Project Management/`](Part%20C%20%E2%80%94%20Project%20Management/) | Sprint 1–3 summary, Jira `SCRUM` board `1` snapshot, `generate_charts.py`, and 4 charts |
| [`Part D — Traceability/README.md`](Part%20D%20%E2%80%94%20Traceability/README.md) | Complete Design → Code / Tests / Manifests / Monitoring / Pipelines / Jira matrix |

---

## Verification Summary

| Check | Result |
| --- | --- |
| Unit & Moq tests (`dotnet test Aspirra.slnx -c Release`) | **188 passed, 0 failed, 0 skipped** (`Student`: 14, `Academic`: 37, `Course`: 10, `Assessment`: 11, `GoalPlanner`: 25, `Habit`: 24, `Skill`: 30, `Notification`: 37) |
| Architecture invariants (`PM3-02`) | `20` services, `20` isolated PostgreSQL schemas, `36` cross-service/external dependencies (`31` internal + `4` `IAIProvider` + `1` `IEmailGateway`), `0` `C4_*` macros |
| Kubernetes & Minikube (`PM3-04`) | `kubectl apply --dry-run=client -f k8s/ -R` passed; `9/9` pods `1/1 Running`; `8/8` `GET /health` `200`; `academic-service` scale `1→3→1`, update `:v1.0→:v1.1`, rollback `:v1.1→:v1.0` passed |
| Prometheus & Grafana (`PM3-05`) | `13/13` scrape targets `health=up`; Grafana `11.3.1` `9`-panel dashboard healthy (`537 MiB`); `AspirraServiceDown` live-fired on `skill-service` `replicas=0` and auto-cleared on restore |
| AWS EC2 pipeline (`PM3-06`) | Implemented in `.github/workflows/ci.yml`, `Jenkinsfile`, `docker-compose.prod.yml`, and `devops/aws/provision-ec2.sh`; live AWS run pending credentials & GitHub `production` secrets |
| Traceability audit (`PM3-09`) | `301` explicit repository paths & `7` wildcards verified (`0` broken paths, `0` empty table cells) |
