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

Run Jenkins locally in Docker. The controller image (`devops/jenkins/Dockerfile`) bundles `jenkins/jenkins:lts-jdk21`, .NET 10 SDK (`10.0.404`), Git, `dotnet-sonarscanner` (`12.1.0`, installed in `/opt/dotnet-tools` so the `jenkins` user can execute it), and the required Jenkins plugins (`workflow-aggregator`, `git`, `junit`, `timestamper`, `credentials-binding`, `plain-credentials`) via `jenkins-plugin-cli`.

Pipeline stages (`Jenkinsfile`):

1. `Checkout` (`develop` from `https://github.com/AIU-SoftWave/Aspirra.git`).
2. `Restore` (`dotnet restore Aspirra.slnx`).
3. `Build` (`dotnet build Aspirra.slnx --no-restore --configuration Release`).
4. `Test` (`dotnet test` with `coverlet.runsettings`, OpenCover coverage, and JUnit XML output published via the `junit` plugin).
5. `SonarQube` (SonarScanner begin/build/end when the `sonar-token` credential exists; skips cleanly with a notice when absent).
6. `Archive` (`archiveArtifacts` for `artifacts/coverage/**` and `artifacts/junit/**`).
7. `Declarative: Post Actions` (logs final pipeline result).

```bash
docker compose -f devops/jenkins/docker-compose.yml up -d --build
```

### Local Jenkins execution evidence (2026-11-28)

Job: `aspirra-pm2` (Pipeline script from SCM, `https://github.com/AIU-SoftWave/Aspirra.git`, branch `*/develop`, commit `a9f5e55`).

| Build | URL | Cache state | Status | Duration | Tests (JUnit) | Archived artifacts |
| --- | --- | --- | --- | ---: | --- | --- |
| `#1` | `http://localhost:8080/job/aspirra-pm2/1/` | Cold NuGet cache (fresh container/volume) | **SUCCESS** | `4m 12s` (`252,198 ms`) | `188 passed, 0 failed, 0 skipped` | `16` files (`1.30 MB` / `1,360,310 bytes`) |
| `#2` | `http://localhost:8080/job/aspirra-pm2/2/` | Warm NuGet cache (reused volume) | **SUCCESS** | `19.0s` (`18,959 ms`) | `188 passed, 0 failed, 0 skipped` | `16` files |

- **SonarQube stage behavior**: Because the `sonar-token` secret text credential was not configured on the local controller, the `withCredentials` guard caught the missing credential cleanly and logged `Skipping SonarQube: the 'sonar-token' credential is not configured (Could not find credentials entry with ID 'sonar-token').` without failing the build. When `sonar-token` is added in Jenkins Global Credentials, the same `dotnet sonarscanner begin/build/end` flow with `/d:sonar.qualitygate.wait=true` executes against SonarCloud.
- **Archived artifacts (16 files)**:
  - 8 OpenCover coverage reports: `artifacts/coverage/<guid>/coverage.opencover.xml` (one per test project).
  - 8 JUnit XML reports: `artifacts/junit/{AcademicService,AssessmentService,CourseService,GoalPlannerService,HabitService,NotificationService,SkillService,StudentService}.Tests-NETCoreApp100.xml`.

#### Sanitized console excerpt (Build `#1`)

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

## GitHub Actions vs Jenkins

Populated from real executions: GitHub Actions run [`46172262399`](https://github.com/AIU-SoftWave/Aspirra/actions/runs/46172262399) (and subsequent push run [`46173077557`](https://github.com/AIU-SoftWave/Aspirra/actions/runs/46173077557) on `develop`) versus local Jenkins `aspirra-pm2` builds `#1` (cold) and `#2` (warm) on `develop` (`a9f5e55`).

| Aspect | GitHub Actions | Jenkins |
| --- | --- | --- |
| Trigger | Automatic push/PR to `develop` (runs `46172262399`, `46173077557`) | Manual / REST API trigger on `*/develop` (`aspirra-pm2` `#1`, `#2`, commit `a9f5e55`) |
| Runner | GitHub-hosted `ubuntu-latest` (ephemeral VM per job) | Local Docker controller (`aspirra-jenkins`, `jenkins/jenkins:lts-jdk21`, persistent `jenkins_home` volume) |
| SDK | .NET `10.0.x` (via `actions/setup-dotnet@v4`) + JDK 21 (in `sonar` job) | Pinned .NET `10.0.404` + JDK 21 + `dotnet-sonarscanner` `12.1.0` baked into image |
| Stages | `test` (restore/build/test/coverage) → `sonar` (SonarCloud) + parallel 6× `docker` (GHCR push) | `Checkout` → `Restore` → `Build` → `Test` (OpenCover + JUnit) → `SonarQube` (guarded) → `Archive` |
| Test result | `test` job passed (`188/188` tests, `0` failed) | `Test` stage + JUnit report passed (`188/188` tests, `0` failed, `0` skipped) |
| Coverage | OpenCover collected (`41.5%` line / `62.8%` branch; `82.9%` new code on SonarCloud) | Same `coverlet.runsettings` OpenCover XML generated for all 8 test projects (8 files archived) |
| Sonar | Ran on `develop` via `SONAR_TOKEN` repo secret (new coverage `82.9%`; `new_security_rating` B tracked in PM2-11 `#64`) | Guarded by `sonar-token` credential; skipped cleanly locally when credential is absent (no secret leaked) |
| Artifacts | `test-coverage` zip uploaded (`190.7 KB` in `46172262399`; `191.8 KB` in `46173077557`) | `16` files archived on controller (`8` OpenCover XML + `8` JUnit XML, `1.30 MB` uncompressed) |
| Duration | `test` job `1m 03s`; `sonar` job `1m 26s`–`1m 41s`; total run `~2m 35s`–`2m 47s` | Build `#1` (cold NuGet): `4m 12s` (`252s`); Build `#2` (warm cache): `19.0s` (`19s`) |
| Result | `test` & 6 `docker` jobs passed; `sonar` gate pending PM2-11 `#64` | **SUCCESS** (green) on both Build `#1` and Build `#2` |

### Comparison narrative

- **Runtime**: GitHub Actions runs on fresh, high-bandwidth cloud VMs, giving consistent ~`1m 03s` `test` job times and parallelizing the 6 Docker builds + Sonar job (`~2m 40s` end-to-end). Local Jenkins paid a heavy one-time cold NuGet download penalty on Build `#1` (`4m 12s`, of which `2m 29s` was `dotnet restore`), but once the persistent Docker volume cached NuGet packages, Build `#2` completed restore + build + 188 tests + coverage + JUnit + archiving in **`19.0s`**.
- **Environment control**: Jenkins gives full control over exact tool versions inside `devops/jenkins/Dockerfile` (pinned .NET SDK `10.0.404`, `dotnet-sonarscanner` `12.1.0`, pre-installed Jenkins plugins, and `DOTNET_SYSTEM_GLOBALIZATION_INVARIANT=1`), avoiding GitHub runner deprecation notices (e.g., Node.js 20 action warnings). The trade-off is maintaining the Dockerfile, plugin list, and credentials ourselves.
- **Artifact retention**: GitHub Actions zips and stores `test-coverage` in GitHub cloud storage (`~191 KB` compressed, default 90-day retention, directly downloadable from PR/run URLs). Jenkins stores uncompressed artifacts locally per build under `jenkins_home` (`16` files, `1.30 MB`, rotated by `buildDiscarder(numToKeepStr: '10')`) and natively parses JUnit XML into per-build test trend graphs.
- **Reproducibility**: GitHub Actions provides strong isolation because every job starts on a clean ephemeral VM, preventing hidden state drift across builds. Local Jenkins is reproducible at the image level via `devops/jenkins/Dockerfile` + `docker-compose.yml`, but its persistent `jenkins_home` workspace and NuGet cache can retain state between builds unless explicitly cleaned (as `Jenkinsfile` does for `artifacts/coverage` and `artifacts/junit`).

## Evidence

| Evidence | Link | Status |
| --- | --- | --- |
| GitHub Actions run | https://github.com/AIU-SoftWave/Aspirra/actions/runs/46172262399 (`test` job: https://github.com/AIU-SoftWave/Aspirra/actions/runs/46172262399/job/141063083294) | `test` & `docker` passed (`sonar` tracked in PM2-11 `#64`) |
| Coverage artifact | `test-coverage` (artifact ID `15273144955`, 190.7 KB) in run `46172262399` | Uploaded |
| SonarQube dashboard | https://sonarcloud.io/project/overview?id=AIU-SoftWave_Aspirra | Active (PR #69 gate passed; `develop` tracked in PM2-11 `#64`) |
| Jenkins build | `http://localhost:8080/job/aspirra-pm2/1/` (cold, `4m 12s`) & `http://localhost:8080/job/aspirra-pm2/2/` (warm, `19.0s`) | **Verified (SUCCESS — 188/188 tests, 16 archived artifacts)** |
| Jenkins console excerpt | Included in `## Jenkins` above (Build `#1`, commit `a9f5e55`, sanitized) | **Verified** |

## Guardrails

- Never commit `SONAR_TOKEN`.
- Never present a local run as a CI run.
- If Sonar or Jenkins is unavailable, state the blocker and submit the verified fallback evidence.
