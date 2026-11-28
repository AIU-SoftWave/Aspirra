# Part B — DevOps

PM2 DevOps evidence: Moq interaction tests, coverage, SonarQube Cloud quality gate, Jenkins pipeline, and a GitHub Actions comparison.

## Scope

| Task | Jira | GitHub | Deliverable |
| --- | --- | --- | --- |
| PM2-10 | `SCRUM-184` | `#63` | Moq tests and coverage in all test projects |
| PM2-11 | `SCRUM-185` | `#64` | SonarQube Cloud analysis and green quality gate |
| PM2-12 | `SCRUM-186` | `#65` | Jenkins pipeline and comparison with GitHub Actions |

## Files to add

```text
coverlet.runsettings             (added)
sonar-project.properties         (added)
Jenkinsfile                      (added)
devops/jenkins/Dockerfile        (added)
devops/jenkins/docker-compose.yml (added)
devops/jenkins/README.md         (added)
```

`.github/workflows/ci.yml` now collects coverage and runs SonarCloud when `SONAR_TOKEN` is configured.

## Test matrix

All 8 test projects in `Aspirra.slnx` pin the same test/coverage package versions (`Moq 4.20.72`, `coverlet.collector 6.0.4`, `JunitXml.TestLogger 6.1.0`).

### PM2 scenario services (5)

| Service | Test project | Interaction focus | Tests | Status |
| --- | --- | --- | ---: | --- |
| Academic | `tests/AcademicService.Tests/` | Goal transition guards, repository save, 400 mapping (`GoalMoqTests.cs`) | 37 | Passing (37/37) |
| GoalPlanner | `tests/GoalPlannerService.Tests/` | `IAIProvider`, `IPlanDraftRepository`, `IGoalClient`, generate & approve flows (`GeneratePlanMoqTests.cs`, `GoalPlannerMoqTests.cs`) | 25 | Passing (25/25) |
| Habit | `tests/HabitService.Tests/` | `IHabitRepository`, streak update, duplicate completion (`CompleteHabitMoqTests.cs`, `HabitMoqTests.cs`) | 24 | Passing (24/24) |
| Skill | `tests/SkillService.Tests/` | `ISkillRepository`, duplicate rejection, state transitions (`AddSkillMoqTests.cs`) | 30 | Passing (30/30) |
| Notification | `tests/NotificationService.Tests/` | `IAssessmentClient`, `IEmailGateway`, `INotificationRepository`, retry (`DeadlineRemindersMoqTests.cs`) | 37 | Passing (37/37) |

### Additional Sprint 1 services (3)

| Service | Test project | Focus | Tests | Status |
| --- | --- | --- | ---: | --- |
| Assessment | `tests/AssessmentService.Tests/` | Assessment CRUD & upcoming deadlines | 11 | Passing (11/11) |
| Course | `tests/CourseService.Tests/` | Course CRUD & progress tracking | 10 | Passing (10/10) |
| Student | `tests/StudentService.Tests/` | Student profile create, view, update | 14 | Passing (14/14) |

## Coverage

Use `coverlet.collector` and OpenCover output.

```bash
dotnet test Aspirra.slnx -c Release \
  --settings coverlet.runsettings \
  --collect:"XPlat Code Coverage" \
  --results-directory artifacts/coverage
```

Record:

- Test count and pass/fail.
- Line and branch coverage per service.
- Coverage artifact URL from GitHub Actions.

Do not claim a coverage percentage until the artifact exists.

Local result (2026-11-28, `dotnet test Aspirra.slnx -c Release` with `coverlet.runsettings`): **188 tests passed, 0 failed, 0 skipped** across all 8 services; overall OpenCover line coverage **41.5%** (`1,730 / 4,166` sequence points) and branch coverage **62.8%** (`394 / 627` branch points). OpenCover XML reports are generated under `artifacts/coverage/**/coverage.opencover.xml` (gitignored).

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

## SonarQube Cloud

- Organization: `aboosalh`
- Project key: `AIU-SoftWave_Aspirra`
- Token: GitHub repository secret `SONAR_TOKEN` and Jenkins credential `sonar-token`

Local analysis:

```bash
dotnet tool install --global dotnet-sonarscanner
dotnet sonarscanner begin \
  /k:"AIU-SoftWave_Aspirra" \
  /o:"aboosalh" \
  /d:sonar.host.url="https://sonarcloud.io" \
  /d:sonar.token="$SONAR_TOKEN" \
  /d:sonar.cs.opencover.reportsPaths="artifacts/coverage/**/coverage.opencover.xml"
dotnet build Aspirra.slnx -c Release
dotnet test Aspirra.slnx -c Release --no-build
dotnet sonarscanner end /d:sonar.token="$SONAR_TOKEN"
```

Quality gate evidence (PR #69, 2026-11-25):

- [x] Quality gate status: **Passed**
- [x] Bugs / vulnerabilities / code smells: 0 bugs, 0 vulnerabilities, 2 code smells
- [x] Coverage on new code: 89.5% (threshold 80%)
- [x] Duplication: 0.0%
- [x] URL: https://sonarcloud.io/project/overview?id=AIU-SoftWave_Aspirra

> One new security issue (docker:S6506, non-HTTPS `curl` in `devops/jenkins/Dockerfile`) was found and fixed by adding `--proto '=https' --tlsv1.2`.

## Jenkins

Run Jenkins locally in Docker. The controller image needs .NET 10 SDK, JDK 21, Git, and `dotnet-sonarscanner`.

> Image build verified 2026-11-25: `aspirra-jenkins:latest` (1.63 GB) with .NET SDK 10.0.404 and
> `dotnet-sonarscanner` 12.1.0. See `devops/jenkins/README.md` for build notes (curl download + invariant globalization).

Pipeline stages:

1. Checkout.
2. `dotnet restore Aspirra.slnx`.
3. `dotnet build Aspirra.slnx -c Release --no-restore`.
4. `dotnet test Aspirra.slnx -c Release --no-build` with coverage.
5. SonarScanner begin/end when `sonar-token` exists.
6. Archive test results and coverage.
7. Publish the build result.

```bash
docker compose -f devops/jenkins/docker-compose.yml up -d --build
```

## GitHub Actions vs Jenkins

Fill this table from real runs, not from expectations.

| Aspect | GitHub Actions | Jenkins |
| --- | --- | --- |
| Trigger | Push/PR to `develop` (run `46172262399`, `e110e2e`) | _pending_ |
| Runner | `ubuntu-latest` | Local Docker agent |
| SDK | .NET 10 | .NET 10 |
| Stages | Restore, build, test, coverage, Sonar, Docker/GHCR | _pending_ |
| Test result | `test` job passed (188/188 tests, 0 failed) | _pending_ |
| Coverage | OpenCover collected (`41.5%` line / `62.8%` branch local; `82.9%` new code on SonarCloud) | _pending_ |
| Sonar | Ran on `develop` (new coverage 82.9%; `new_security_rating` B tracked in PM2-11 `#64`) | _pending_ |
| Artifacts | `test-coverage` uploaded (ID `15273144955`, 190,700 bytes) | _pending_ |
| Duration | `test` job 1m 03s (run total ~2m 47s) | _pending_ |
| Result | `test` & 6 `docker` jobs passed; `sonar` gate pending PM2-11 `#64` | _pending_ |

## Evidence

| Evidence | Link | Status |
| --- | --- | --- |
| GitHub Actions run | https://github.com/AIU-SoftWave/Aspirra/actions/runs/46172262399 (`test` job: https://github.com/AIU-SoftWave/Aspirra/actions/runs/46172262399/job/141063083294) | `test` & `docker` passed (`sonar` tracked in PM2-11 `#64`) |
| Coverage artifact | `test-coverage` (artifact ID `15273144955`, 190.7 KB) in run `46172262399` | Uploaded |
| SonarQube dashboard | https://sonarcloud.io/project/overview?id=AIU-SoftWave_Aspirra | Active (PR #69 gate passed; `develop` tracked in PM2-11 `#64`) |
| Jenkins build | _pending_ | Pending (PM2-12 `#65`) |
| Jenkins console excerpt | _pending_ | Pending (PM2-12 `#65`) |

## Guardrails

- Never commit `SONAR_TOKEN`.
- Never present a local run as a CI run.
- If Sonar or Jenkins is unavailable, state the blocker and submit the verified fallback evidence.
