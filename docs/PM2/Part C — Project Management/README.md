# Part C — Project Management

PM2 project-management evidence: Sprint 1 actuals, Sprint 2 execution, planned vs. actual velocity, estimation error, burndown evidence, and the revised 12-week product plan.

> **Source of truth:** Jira Scrum (`https://aspirra.atlassian.net`, project `SCRUM`, board ID `1`). Status snapshot taken from live Jira on **2026-11-28**.

## Sprint overview

| Sprint | Jira ID | Goal | Start | End | State | Committed | Completed |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Sprint 1 — Foundation | `1` | Core academic foundation and first AI plan (16 product stories) | 2026-10-22 | 2026-11-04 (closed 2026-10-28) | Closed | 46 SP | 46 SP |
| Sprint 2 — Design & DevOps | `39` | PM2 design and DevOps evidence (15 PM2 tasks, Epic `SCRUM-174`) | 2026-11-12 | 2026-11-28 | Active | 48 SP | 25 SP (in progress) |
| Sprint 3 — Product increment 2 | — | C9 Sprint 2 product scope (15 stories, deferred by PM2) | Weeks 5–6 | Weeks 5–6 | Planned | 50 SP | — |
| Sprint 4 — Product increment 3 | — | C9 Sprint 3 product scope (16 stories) | Weeks 7–8 | Weeks 7–8 | Planned | 49 SP | — |
| Sprint 5 — Product increment 4 | — | C9 Sprint 4 product scope (16 stories) | Weeks 9–10 | Weeks 9–10 | Planned | 49 SP | — |
| Sprint 6 — Product increment 5 | — | C9 Sprint 5 product scope (10 stories; consumes C9 buffer) | Weeks 11–12 | Weeks 11–12 | Planned | 31 SP | — |

## Sprint 2 — committed tasks

All 15 PM2 tasks under Epic `SCRUM-174` (*PM2 — Software Design & DevOps*) committed to Jira Sprint `39` (*Sprint 2 — Design & DevOps*). Statuses reflect live Jira as of **2026-11-28**.

| ID | Jira | GitHub | Task | Owner | SP | Jira Status |
| --- | --- | --- | --- | --- | --- | --- |
| PM2-01 | `SCRUM-175` | `#54` | Updated class diagrams | Ahmed | 3 | Done |
| PM2-02 | `SCRUM-176` | `#55` | Object diagram: Complete Goal | Ahmed | 1 | Done |
| PM2-03 | `SCRUM-177` | `#56` | Sequence diagram: Complete Goal | Ahmed | 2 | Done |
| PM2-04 | `SCRUM-178` | `#57` | Collaboration diagram: Complete Goal | Ahmed | 2 | Done |
| PM2-05 | `SCRUM-179` | `#58` | State diagram + invalid transitions: Goal | Ahmed | 3 | Done |
| PM2-06 | `SCRUM-180` | `#59` | Design set: Generate Goal Plan | Yomna | 5 | In Progress |
| PM2-07 | `SCRUM-181` | `#60` | Design set: Complete Habit + streak | Mostafa | 5 | Done |
| PM2-08 | `SCRUM-182` | `#61` | Design set: Add Skill | Arwa | 3 | Done |
| PM2-09 | `SCRUM-183` | `#62` | Design set: Send Deadline Reminders | Muhammed | 3 | Done |
| PM2-10 | `SCRUM-184` | `#63` | Moq tests + coverage | Ahmed | 5 | In Progress |
| PM2-11 | `SCRUM-185` | `#64` | SonarQube Cloud quality gate | Ahmed | 3 | Done |
| PM2-12 | `SCRUM-186` | `#65` | Jenkins pipeline + comparison | Ahmed | 5 | In Progress |
| PM2-13 | `SCRUM-187` | `#66` | Sprint table, velocity, new plan | Ahmed | 2 | In Progress |
| PM2-14 | `SCRUM-188` | `#67` | Design → code traceability matrix | Ahmed | 3 | Idea |
| PM2-15 | `SCRUM-189` | `#68` | Report, PDF, submission index | Ahmed | 3 | Idea |
| **Total** | **15 tasks** | **#54–#68** | | **5 members** | **48** | **9 Done (25 SP) · 4 In Progress (17 SP) · 2 Idea (6 SP)** |

> **Close-out rule:** Do not mark any task `Done` in Jira or this table before its PR is merged and evidence exists. Refresh this table at Sprint 2 close-out when `PM2-15` compiles the final report.

## Velocity & estimation error

Estimation error is calculated using the course formula:

$$\text{Estimation Error (\%)} = \frac{\text{actual} - \text{planned}}{\text{planned}} \times 100$$

| Sprint | Type | Planned (SP) | Actual (SP) | Estimation Error | Notes |
| --- | --- | --- | --- | --- | --- |
| Sprint 1 — Foundation | Product | 46 | 46 | `0.0%` | `(46 - 46) / 46 × 100 = 0.0%`. All 16 stories `Done`; closed 2026-10-28 (92.0% of 50 SP team capacity). |
| Sprint 2 — Design & DevOps _(snapshot 2026-11-28)_ | Process / PM2 | 48 | 25 | `-47.9%` | `(25 - 48) / 48 × 100 = -47.9%` mid-sprint snapshot: 9/15 tasks `Done` (25 SP), 4 `In Progress` (17 SP), 2 `Idea` (6 SP). |
| Sprint 2 — Design & DevOps _(projected close-out)_ | Process / PM2 | 48 | 48 | `0.0%` | Final close-out will record `48 / 48 SP` (`0.0%`) once the remaining 6 tasks (`PM2-06`, `PM2-10`, `PM2-12`, `PM2-13`, `PM2-14`, `PM2-15`) complete and transition to `Done`. |

### Capacity & velocity summary

- **Team capacity (from C9):** 5 developers × 10 working days/sprint ÷ 1 day/SP = **50 SP/sprint**.
- **Sprint 1 actual velocity:** **46 SP/sprint** (100% of committed scope; 92% of 50 SP capacity).
- **Sprint 2 committed load:** **48 SP** (96% of 50 SP capacity), confirming that the PM2 design/DevOps workload fits within a single 2-week sprint without overloading the team.

## Revised 12-week product plan

In `docs/proposal/09-C9-estimation-and-sprint-plan.md`, the 73 product user stories (**225 SP**) were planned across Sprints 1–5 (`46 + 50 + 49 + 49 + 31 = 225 SP`), leaving Sprint 6 (Weeks 11–12) as a 2-week schedule buffer. Because PM2 occupies Sprint 2 (**48 SP** of design, testing, and DevOps work), C9 product Sprints 2–5 shift forward by one sprint into Sprints 3–6:

| Sprint | Weeks | Scope | Product SP | Process SP | Total SP | Remaining Product Backlog | Fits Capacity (≤ 50 SP)? | Reason / Schedule Impact |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Sprint 1 | 1–2 | C9 Sprint 1 — Foundation (16 stories) | 46 | 0 | 46 | 179 SP | Yes (46 ≤ 50) | Completed (`Done`, closed 2026-10-28) |
| Sprint 2 | 3–4 | PM2 — Design & DevOps (15 tasks, `SCRUM-175`–`SCRUM-189`) | 0 | 48 | 48 | 179 SP | Yes (48 ≤ 50) | Active PM2 milestone; pauses product backlog burn |
| Sprint 3 | 5–6 | C9 Sprint 2 — AI Study Plan, Smart Scheduling, Dashboard, Reminders (15 stories) | 50 | 0 | 50 | 129 SP | Yes (50 ≤ 50) | Deferred by 1 sprint due to PM2 |
| Sprint 4 | 7–8 | C9 Sprint 3 — Adaptive Planning, Workload, Early Warning, Admin Core (16 stories) | 49 | 0 | 49 | 80 SP | Yes (49 ≤ 50) | Follows Sprint 3 |
| Sprint 5 | 9–10 | C9 Sprint 4 — Career Roadmaps, Skills, Portfolio, Job Prep, Admin Analytics (16 stories) | 49 | 0 | 49 | 31 SP | Yes (49 ≤ 50) | Follows Sprint 4 |
| Sprint 6 | 11–12 | C9 Sprint 5 — AI Coach, Study Groups, Retention Metrics (10 stories) | 31 | 0 | 31 | 0 SP | Yes (31 ≤ 50) | Consumes original C9 Sprint 6 buffer (19 SP slack remains inside Sprint 6) |
| **Total** | **12 weeks** | **73 product stories + 15 PM2 tasks** | **225** | **48** | **273** | **0 SP** | **Yes (273 ≤ 300 max)** | **Full C9 scope preserved; 2-week buffer consumed** |

### Reconciliation check

- **Sprint 1 product delivered:** `46 SP`
- **Remaining product backlog (Sprints 3–6):** `50 + 49 + 49 + 31 = 179 SP`
- **Total product backlog:** `46 + 179 = 225 SP` (matches `08-C8-product-backlog.md` and `09-C9-estimation-and-sprint-plan.md` exactly)
- **Sprint 2 PM2 process sprint:** `48 SP` (`SCRUM-175`–`SCRUM-189`, Epic `SCRUM-174`)
- **Total 12-week effort vs. capacity:** `273 SP` committed vs. `300 SP` maximum capacity (`5 developers × 12 weeks × 5 days/week = 300 SP`, 91.0% utilization).
- **Buffer trade-off:** The original 2-week buffer (C9 Sprint 6) is consumed. Any new scope or mid-sprint spillover in Sprints 3–5 must be offset by an explicit scope trade-off or absorbed into the 19 SP remaining capacity of Sprint 6.

## Burndown evidence

### Jira links

- **Jira site:** https://aspirra.atlassian.net
- **Scrum board (ID `1`):** https://aspirra.atlassian.net/jira/software/projects/SCRUM/boards/1
- **Sprint 1 (`ID 1` — Sprint 1 — Foundation):** Closed 2026-10-28 (`46 / 46 SP` burned, `0 SP` remaining)
- **Sprint 2 (`ID 39` — Sprint 2 — Design & DevOps):** Active (`25 / 48 SP` burned, `23 SP` remaining as of 2026-11-28)
- **Jira reports / burndown view:** https://aspirra.atlassian.net/jira/software/projects/SCRUM/boards/1/reports

### Release burndown trajectory (product backlog, 225 SP)

| Point in time | C9 Ideal Remaining | C9 Planned Remaining | Revised Planned Remaining | Actual Remaining |
| --- | --- | --- | --- | --- |
| Start (Week 0) | 225 SP | 225 SP | 225 SP | 225 SP |
| End of Sprint 1 (Week 2) | 180 SP | 179 SP | 179 SP | 179 SP |
| End of Sprint 2 (Week 4 — PM2) | 135 SP | 129 SP | 179 SP | 179 SP _(PM2: 25/48 SP done)_ |
| End of Sprint 3 (Week 6) | 90 SP | 80 SP | 129 SP | _pending_ |
| End of Sprint 4 (Week 8) | 45 SP | 31 SP | 80 SP | _pending_ |
| End of Sprint 5 (Week 10) | 0 SP | 0 SP | 31 SP | _pending_ |
| End of Sprint 6 (Week 12) | 0 SP | 0 SP | 0 SP | _pending_ |

### Manual UI screenshot checklist

> **Honest note on Jira UI screenshots:** `acli jira` does not export visual chart images from Jira Cloud, so the three web UI screenshots below must be captured manually from an authenticated browser session at https://aspirra.atlassian.net/jira/software/projects/SCRUM/boards/1 before final PDF assembly (`PM2-15`).

- [ ] Jira Scrum board screenshot (`SCRUM` board `1`, Sprint 2 active view) → save under `docs/PM2/Part C — Project Management/evidence/jira-board-sprint2.png`
- [ ] Sprint 1 (`id 1`) burndown chart screenshot → save under `docs/PM2/Part C — Project Management/evidence/sprint1-burndown.png`
- [ ] Sprint 2 (`id 39`) burndown chart screenshot → save under `docs/PM2/Part C — Project Management/evidence/sprint2-burndown.png`

## Risks

| Risk | Impact | Mitigation |
| --- | --- | --- |
| Design sprint reduces product delivery time | Schedule buffer consumed; zero full-sprint buffer left | Defer C9 Sprint 2 to Sprint 3, freeze product scope, and use the 19 SP slack in Sprint 6 only for unavoidable spillover |
| Remaining Sprint 2 tasks (`PM2-06`, `PM2-10`, `PM2-12`, `PM2-14`, `PM2-15`) slip past Nov 28 | Incomplete PM2 submission or negative Sprint 2 velocity variance | Track daily status in Jira Sprint `39`; land code/test PRs before running `PM2-14` traceability and `PM2-15` PDF export |
| Jira web UI burndown screenshots omitted | Missing visual evidence for Part C grading | Capture board + Sprint 1/2 burndown screenshots manually from `aspirra.atlassian.net` prior to `PM2-15` PDF build |
| Sonar token or quality gate failure | Blocked merge or red CI gate | Keep `SONAR_TOKEN` secret configured and `/d:sonar.qualitygate.wait=true` enforced in CI |
| Jenkins environment drift | Pipeline diverges from GitHub Actions | Pin .NET SDK (`10.0.404`) and `dotnet-sonarscanner` (`12.1.0`) in `devops/jenkins/Dockerfile` |
| Last-day PDF failure | Delayed submission | Build `docs/PM2/report.pdf` early and re-verify after final edits |
