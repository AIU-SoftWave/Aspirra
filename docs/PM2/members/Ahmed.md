# Ahmed Mohamed Ahmed — PM2 Contribution

- **GitHub:** `AbooSalh`
- **Role:** Team leader; PM2 lead
- **Jira epic:** [SCRUM-174](https://aspirra.atlassian.net/browse/SCRUM-174)
- **Tasks:** `SCRUM-175`–`SCRUM-179`, `SCRUM-184`–`SCRUM-189`
- **GitHub issues:** `#54`–`#58`, `#63`–`#68`
- **Committed SP:** 32 (32 SP completed)

## Deliverables

- [x] PM2-01 updated class diagrams (`#54`, PR `#71`)
- [x] PM2-02 Complete Goal object diagram (`#55`, PR `#69`)
- [x] PM2-03 Complete Goal sequence diagram (`#56`, PR `#69`)
- [x] PM2-04 Complete Goal collaboration diagram (`#57`, PR `#69`)
- [x] PM2-05 Goal state diagram and invalid-transition tests (`#58`, PR `#69`)
- [x] PM2-10 Moq tests and OpenCover coverage across all 8 services (`#63`, PR `#79`)
- [x] PM2-11 SonarQube Cloud quality gate (`#64`, PR `#69`, `#77`–`#81`)
- [x] PM2-12 Jenkins Docker controller, pipeline execution, and GitHub Actions comparison (`#65`, PR `#80`)
- [x] PM2-13 Sprint 1/2 table, velocity, estimation error, and revised 12-week plan (`#66`, PR `#77`)
- [x] PM2-14 Design → code traceability matrix and PM2 folder consolidation (`#67`, PR `#81`)
- [x] PM2-15 Consolidated report, A4 PDF, submission index, and member checklists (`#68`)

## Evidence

| Evidence | Link |
| --- | --- |
| Base commit | `0b6e9bb` (`develop`; tagged `pm2-submission` upon PR merge) |
| PRs | [#69](https://github.com/AIU-SoftWave/Aspirra/pull/69), [#71](https://github.com/AIU-SoftWave/Aspirra/pull/71), [#77](https://github.com/AIU-SoftWave/Aspirra/pull/77), [#79](https://github.com/AIU-SoftWave/Aspirra/pull/79), [#80](https://github.com/AIU-SoftWave/Aspirra/pull/80), [#81](https://github.com/AIU-SoftWave/Aspirra/pull/81) |
| CI run | https://github.com/AIU-SoftWave/Aspirra/actions/runs/46172262399 (`188/188` passed) |
| Coverage | `test-coverage` artifact `15273144955` (`41.5%` line / `62.8%` branch OpenCover; `AcademicService` `51.8%` line / `72.0%` branch) |
| SonarQube | https://sonarcloud.io/project/overview?id=AIU-SoftWave_Aspirra (Quality Gate **Passed** on PRs `#69`, `#77`–`#81`) |
| Jenkins | `http://localhost:8080/job/aspirra-pm2/1/` (`4m 12s`, cold) & `#2` (`19.0s`, warm) — **SUCCESS**, `188/188` passed, `16` archived artifacts |
| Report PDF | [`docs/PM2/report.pdf`](../report.pdf) |

## Review performed

- Reviewed and merged PR `#72` (Mostafa — Complete Habit + streak), PR `#74` (Muhammed — Send Deadline Reminders), PR `#76` (Arwa — Add Skill), and PR `#78` (Yomna — Generate Goal Plan); verified diagram consistency, class-link traceability, and Moq test execution across all 8 services.

## Self-assessment

- **What went well:** All 15 PM2 tasks (`48/48 SP`) landed cleanly with zero fabricated metrics, pinned test/coverage packages across all 8 test projects, passing SonarCloud PR quality gates, and reproducible local Docker Jenkins builds (`19.0s` warm).
- **What was challenging:** Coordinating the two new service slices (`SkillService` and `NotificationService`) alongside DevOps tooling required careful integration testing and fixing a SonarCloud `docker:S6506` finding in `devops/jenkins/Dockerfile`.
- **Next improvement:** Keep SonarCloud quality gate checks running on every feature PR in Sprints 3–6 and automate PDF regeneration on release tags.
