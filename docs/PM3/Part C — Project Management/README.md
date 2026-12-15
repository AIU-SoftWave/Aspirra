# Part C — Project Management

PM3 project-management evidence for Aspirra (`#88`, `SCRUM-198`): updated Sprint 1–3 plan table, live Jira Sprint 3 (`id 72`) backlog and board state, planned vs. actual sprint burndown charts for Sprints 1–3, and whole-project estimation error analysis against the C9/C10 proposal baselines.

> **Source of truth:** Jira Scrum (`https://aspirra.atlassian.net`, project `SCRUM`, board ID `1`). Snapshot recorded on **2026-12-15**.

---

## 1. Updated sprint plan table (Sprints 1–3)

| Sprint | Jira ID | Goal | Dates | State | Tasks / Stories | Planned (SP) | Completed (SP) | Velocity | Commitment Error |
| --- | --- | --- | --- | --- | --- | ---: | ---: | --- | ---: |
| **Sprint 1 — Foundation** | `1` / `6` | Core academic foundation, profile, goals, courses, assessments, habits, and first AI goal planner | 2026-10-22 → 2026-11-04 *(closed 2026-10-28)* | Closed | 16 stories (`SCRUM-101`–`144`) | 46 | 46 | 46 SP/sprint (92.0% of 50 SP) | `0.0%` |
| **Sprint 2 — Design & DevOps** | `39` | PM2 UML design sets, Moq coverage, SonarQube Cloud gate, Jenkins pipeline, traceability, and PDF report | 2026-11-12 → 2026-11-28 | Active *(close-out 2026-11-28)* | 15 tasks (`SCRUM-175`–`189`, Epic `SCRUM-174`) | 48 | 48 | 48 SP/sprint (96.0% of 50 SP) | `0.0%` |
| **Sprint 3 — Design, DevOps & Final Delivery** | `72` | PM3 design & DevOps (Activity, Container/Component, Deployment, Kubernetes, Prometheus/Grafana, AWS EC2, Sprint metrics, Traceability, Report) + PM4 final delivery (`v1.0.0`, README, demo video) | 2026-11-29 → 2026-12-19 *(snapshot 2026-12-15)* | Active | 16 tasks (`SCRUM-192`–`207`, Epics `SCRUM-190`, `SCRUM-191`) | 48 | 0 *(19 SP In Progress)* | 0 SP burned to date *(target: 48 SP)* | `-100.0%` mid-sprint *(target: `0.0%`)* |
| **Total (Sprints 1–3)** | `1/6`, `39`, `72` | **Product increment 1 + PM2 + PM3/PM4 milestones** | **2026-10-22 → 2026-12-19** | — | **47 workitems** | **142** | **94** *(48 active)* | **47.0 SP/sprint avg (S1–S2)** | **`-2.1%` vs. C9 cumulative** |

> **Jira Sprint 1 ID note:** Jira board `1` holds two closed sprint records named `Sprint 1 — Foundation`: `id 1` (`2026-10-22` → `2026-11-04`, 0 items) and `id 6` (`2026-10-28` → `2026-11-04`, holding all 16 resolved stories `SCRUM-101`–`144`). Both are referenced here for audit clarity.
>
> **Sprint 3 capacity note:** Standard 2-week sprint capacity from [`docs/proposal/09-C9-estimation-and-sprint-plan.md`](../../proposal/09-C9-estimation-and-sprint-plan.md) is `5 developers × 10 working days = 50 SP`. Sprint 3 spans 3 calendar weeks (`2026-11-29` → `2026-12-19`, 15 working days = `75 SP` ceiling) to cover both PM3 (`2026-12-18`) and PM4 (`2026-12-19`); its `48 SP` commitment sits below even the 2-week capacity (`96.0%` of 50 SP, `64.0%` of 75 SP).

### Product backlog reconciliation

- **C9 product backlog (`08-C8` / `09-C9`):** `73` user stories totaling `225 SP` (`SCRUM-101`–`173` across Epics `SCRUM-8`–`SCRUM-27`).
- **Delivered in Sprint 1:** `16` stories = `46 SP` (`Done`).
- **Remaining C9 product stories in Jira backlog (`Idea`):** `57` stories = `179 SP` (`SCRUM-107`, `SCRUM-110`–`112`, `SCRUM-116`, `SCRUM-120`–`142`, `SCRUM-145`–`173`), deferred beyond the course's PM2 and PM3/PM4 process/delivery sprints (`96 SP` total across Sprints 2–3).

---

## 2. Jira board & Sprint 3 workitems (`id 72`)

- **Jira board:** https://aspirra.atlassian.net/jira/software/projects/SCRUM/boards/1
- **Jira reports / burndown view:** https://aspirra.atlassian.net/jira/software/projects/SCRUM/boards/1/reports
- **PM3 Epic (`#93`):** [`SCRUM-190`](https://aspirra.atlassian.net/browse/SCRUM-190) — *PM3 — Software Design & DevOps* (`33 SP`, 9 tasks, due `2026-12-18`)
- **PM4 Epic (`#101`):** [`SCRUM-191`](https://aspirra.atlassian.net/browse/SCRUM-191) — *PM4 — Final Delivery* (`15 SP`, 7 tasks, due `2026-12-19`)

| ID | Jira Key | Parent Epic | GitHub | Task | Owner | SP | Jira Status (2026-12-15) |
| --- | --- | --- | --- | --- | --- | ---: | --- |
| `PM3-01` | `SCRUM-192` | `SCRUM-190` | `#84` | Activity diagram for main business flow | Yomna | 3 | In Progress |
| `PM3-02` | `SCRUM-193` | `SCRUM-190` | `#85` | Updated Container & Component diagrams (UML 2.x) | Yomna | 5 | In Progress |
| `PM3-03` | `SCRUM-194` | `SCRUM-190` | `#89` | Deployment diagram matching Kubernetes manifests | Muhammed | 3 | Idea |
| `PM3-04` | `SCRUM-195` | `SCRUM-190` | `#86` | Kubernetes manifests & Minikube operations | Ahmed | 5 | In Progress |
| `PM3-05` | `SCRUM-196` | `SCRUM-190` | `#90` | Prometheus & Grafana dashboard and alert rule | Mostafa | 5 | Idea |
| `PM3-06` | `SCRUM-197` | `SCRUM-190` | `#87` | AWS EC2 automated deployment with manual approval | Ahmed | 3 | In Progress |
| `PM3-07` | `SCRUM-198` | `SCRUM-190` | `#88` | Sprint table, Jira board, burndown & estimation error chart | Arwa | 3 | In Progress |
| `PM3-08` | `SCRUM-199` | `SCRUM-190` | `#92` | Final SWE report & PDF (all final diagrams) | Ahmed | 3 | Idea |
| `PM3-09` | `SCRUM-200` | `SCRUM-190` | `#91` | Design → code traceability matrix | Muhammed | 3 | Idea |
| `PM4-01` | `SCRUM-201` | `SCRUM-191` | `#94` | Complete repository check, v1.0.0 release & release zip | Ahmed | 1 | Idea |
| `PM4-02` | `SCRUM-202` | `SCRUM-191` | `#95` | Final README.md (architecture, run guides, CI/CD, sprint metrics, links) | Arwa | 3 | Idea |
| `PM4-03` | `SCRUM-203` | `SCRUM-191` | `#100` | Final Demo Video: CI/CD, K8s, Monitoring & assembly (<=10 min) | Ahmed | 3 | Idea |
| `PM4-04` | `SCRUM-204` | `SCRUM-191` | `#96` | Demo video segment: Goal, Study, Scheduling & Adaptation | Yomna | 2 | Idea |
| `PM4-05` | `SCRUM-205` | `SCRUM-191` | `#97` | Demo video segment: Habit, Analytics, Prediction & AI Coach | Mostafa | 2 | Idea |
| `PM4-06` | `SCRUM-206` | `SCRUM-191` | `#98` | Demo video segment: Career, Skill, Portfolio & Job Prep | Arwa | 2 | Idea |
| `PM4-07` | `SCRUM-207` | `SCRUM-191` | `#99` | Demo video segment: Dashboard, Notification, Study Group & Admin | Muhammed | 2 | Idea |
| **Total** | **16 tasks** | `SCRUM-190`/`191` | **#84–#100** | | **5 members** | **48** | **5 In Progress (19 SP), 11 Idea (29 SP)** |

### Member workload balance in Sprint 3

- **Ahmed (`AbooSalh`):** `5 + 3 + 3 + 1 + 3 = 15 SP` (`PM3-04, PM3-06, PM3-08, PM4-01, PM4-03`)
- **Yomna (`yomnaElmenawy`):** `3 + 5 + 2 = 10 SP` (`PM3-01, PM3-02, PM4-04`)
- **Arwa (`ArwaMohey`):** `3 + 3 + 2 = 8 SP` (`PM3-07, PM4-02, PM4-06`)
- **Muhammed (`muhammedhanii`):** `3 + 3 + 2 = 8 SP` (`PM3-03, PM3-09, PM4-07`)
- **Mostafa (`Mostafa-abozead`):** `5 + 2 = 7 SP` (`PM3-05, PM4-05`)

### Live Jira Board, Backlog & Sprint Insights Screenshots

Captured directly from `https://aspirra.atlassian.net` (`SCRUM` board `1`) on **2026-12-15**:

#### Sprint 3 Active Scrum Board (`id 72`)
![Jira Sprint 3 Scrum Board](screenshots/jira-sprint3-board.png)

#### Backlog & Sprint 2 / Sprint 3 Overview (`16` Sprint 3 items, `48 SP`)
![Jira Backlog and Sprints 2-3](screenshots/jira-backlog-sprints.png)

#### Jira Sprint Insights & Burndown Drawers (Sprints 2 & 3)
![Jira Sprint 2 Insights & Burndown](screenshots/jira-sprint2-insights-burndown.png)

![Jira Sprint 3 Insights & Burndown](screenshots/jira-sprint3-insights-burndown.png)

---

## 3. Sprint burndown charts (planned vs. actual)

Every burndown chart below is generated from verified Jira `customfield_10016` (Story Points) and `resolutiondate` timestamps via [`generate_charts.py`](generate_charts.py).

### Sprint 1 — Foundation (`id 1` / `id 6`)

![Sprint 1 Planned vs. Actual Burndown](charts/sprint-1-burndown.png)

| Date | Planned Remaining (SP) | Actual Remaining (SP) | Jira Evidence |
| --- | ---: | ---: | --- |
| 2026-10-22 (Start) | 46.0 | 46 | 16 product stories committed (`SCRUM-101`–`144`) |
| 2026-10-27 | 28.3 | 46 | Stories in active implementation prior to Jira close-out |
| 2026-10-28 (Closed) | 24.8 | 0 | All 16 stories (`46 SP`) transitioned to `Done` (`resolutiondate: 2026-10-28`); sprint closed 7 calendar days ahead of `2026-11-04` |
| 2026-11-04 (End) | 0.0 | 0 | `46 / 46 SP` completed |

### Sprint 2 — Design & DevOps (`id 39`)

![Sprint 2 Planned vs. Actual Burndown](charts/sprint-2-burndown.png)

| Date | Planned Remaining (SP) | Actual Remaining (SP) | Jira Evidence |
| --- | ---: | ---: | --- |
| 2026-11-12 (Start) | 48.0 | 48 | 15 PM2 tasks (`SCRUM-175`–`189`, Epic `SCRUM-174`) |
| 2026-11-24 | 12.0 | 48 | Design diagrams, tests, and CI setup in feature branches |
| 2026-11-25 | 9.0 | 34 | `14 SP` resolved in Jira (`SCRUM-175`..`179`, `SCRUM-185`) matching PRs `#69`–`#71` |
| 2026-11-28 (Close-out) | 0.0 | 0 | Remaining `34 SP` resolved in Jira (`SCRUM-180`..`184`, `SCRUM-186`..`189`) matching PRs `#72`–`#83`; `48 / 48 SP` completed |

### Sprint 3 — Design, DevOps & Final Delivery (`id 72`)

![Sprint 3 Planned vs. Actual Burndown](charts/sprint-3-burndown.png)

| Date | Planned Remaining (SP) | Actual / Projected Remaining (SP) | Jira Evidence / Milestone |
| --- | ---: | ---: | --- |
| 2026-11-29 (Start) | 48.0 | 48 *(observed)* | 16 tasks (`33 SP` PM3 + `15 SP` PM4) committed to Sprint 3 (`id 72`) |
| 2026-12-15 (Snapshot) | 9.6 | 48 *(observed)* | `0 SP` `Done` on `develop` (`1c3ae9b`); `19 SP` actively `In Progress` (`SCRUM-192, 193, 195, 197, 198`) |
| 2026-12-18 (Target) | 2.4 | 15 *(projected)* | PM3 freeze target: `33 SP` (`PM3-01`–`PM3-09`) merged and `Done` |
| 2026-12-19 (Target) | 0.0 | 0 *(projected)* | PM4 final delivery target: remaining `15 SP` (`PM4-01`–`PM4-07`) `Done` |

---

## 4. Whole-project estimation error over time

Following [`docs/PM2/Part C — Project Management/README.md`](../../PM2/Part%20C%20—%20Project%20Management/README.md) and [`docs/proposal/10-C10-pert-estimation-error.md`](../../proposal/10-C10-pert-estimation-error.md), estimation error is defined as:

$$\text{Estimation Error (\%)} = \frac{\text{Actual} - \text{Estimated}}{\text{Estimated}} \times 100$$

where positive values (`+`) indicate underestimation (actual or expected effort exceeded the estimate) and negative values (`-`) indicate overestimation or unburned scope.

![Whole-Project Estimation Error Over Time](charts/estimation-error-over-time.png)

### Quantitative summary

| Checkpoint | Date | Metric & Basis | Estimated | Actual / Observed | Error (%) | Interpretation |
| --- | --- | --- | ---: | ---: | ---: | --- |
| **C10 PERT (Sprint 1 scope)** | 2026-10-22 | PERT $E = (O+4M+P)/6$ vs. Planning Poker $M$ (16 stories) | 46.00 d | 50.08 d *(expected)* | `+8.9%` | PERT predicted a `+4.08` person-day risk buffer above single-point $M$ |
| **C10 PERT (Full backlog)** | 2026-10-22 | PERT $E(\text{total})$ vs. C9 $\sum M$ (73 stories) | 225.00 d | 249.00 d *(expected)* | `+10.7%` | Single-point backlog was 24.00 days (`10.7%`) optimistic |
| **Sprint 1 close-out** | 2026-10-28 | Completed vs. Committed SP (`SCRUM-101`–`144`) | 46 SP | 46 SP | `0.0%` | All 16 stories finished within Sprint 1 (closed 7 days early) |
| **Sprint 2 close-out** | 2026-11-28 | Completed vs. Committed SP (`SCRUM-175`–`189`) | 48 SP | 48 SP | `0.0%` | All 15 PM2 tasks completed; cumulative total effort `94 vs. 96 SP` C9 (`-2.1%`) |
| **Sprint 2 (Product-only)** | 2026-11-28 | Cumulative Product SP burned vs. C9 planned (`46 + 50`) | 96 SP | 46 SP | `-52.1%` | PM2 design/DevOps sprint paused product backlog burn |
| **Sprint 3 snapshot** | 2026-12-15 | Completed vs. Committed SP (`SCRUM-192`–`207`) | 48 SP | 0 SP | `-100.0%` | Mid-sprint snapshot before PR merges (`19 SP` In Progress; cumulative total `94 vs. 145 SP` = `-35.2%`) |
| **Sprint 3 target** | 2026-12-19 | Target Total SP vs. C9 Cumulative (`46 + 50 + 49`) | 145 SP | 142 SP *(target)* | `-2.1%` | Total delivered effort (`46 + 48 + 48 = 142 SP`) stays within `2.1%` of C9 capacity; product-only burn remains `46 vs. 145 SP` (`-68.3%`) due to PM2 + PM3/PM4 milestones |

### Key findings

1. **Consistent sprint-level estimation accuracy (`0.0%` commitment error in Sprints 1 and 2):** When tasks are decomposed at the 1–5 SP granularity and owned by the 5-member team, actual velocity (`46 SP` in Sprint 1, `48 SP` in Sprint 2) matched sprint commitments with `0.0%` error and `92%–96%` utilization of the `50 SP` 2-week capacity.
2. **Schedule displacement came from unmodeled process milestones, not velocity collapse:** Total cumulative output (`46 + 48 + 48 = 142 SP` projected through Sprint 3) tracks within **`-2.1%`** of the original C9 3-sprint cumulative target (`145 SP`). The `-52.1%` (Sprint 2) and `-68.3%` (Sprint 3) gaps on the **product-only** curve reflect deliberate milestone prioritization of PM2, PM3, and PM4 graded deliverables over unscheduled C9 product sprints.
3. **Mid-sprint Jira lag risk in Sprint 3 (`2026-12-15`):** Just as Sprint 2 saw `34 / 48 SP` resolved on its final close-out day (`2026-11-28`), Sprint 3 currently stands at `0 / 48 SP` `Done` with 3 days remaining until PM3 freeze (`2026-12-18`). Merging the `19 SP` already `In Progress` (`PM3-01, 02, 04, 06, 07`) and completing `PM3-03, 05, 08, 09` (`14 SP`) before `2026-12-18` is required to avoid last-day integration congestion.

---

## 5. Reproducibility

To regenerate all four figures from [`generate_charts.py`](generate_charts.py) (requires Python 3.10+ and `matplotlib`):

```bash
python3 "docs/PM3/Part C — Project Management/generate_charts.py"
```
