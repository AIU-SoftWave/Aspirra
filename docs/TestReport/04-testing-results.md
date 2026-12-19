# 4. Testing Results

Generated: 2026-11-28 on branch `develop`.

## Pass / fail summary

| Test project | Mapped TCs | Executions Passed | Failed | Not run | Total Executions |
|---|---|---|---|---|---|
| AcademicService.Tests | 37 | 37 | 0 | 0 | 37 |
| AssessmentService.Tests | 11 | 11 | 0 | 0 | 11 |
| CourseService.Tests | 10 | 10 | 0 | 0 | 10 |
| GoalPlannerService.Tests | 25 | 25 | 0 | 0 | 25 |
| HabitService.Tests | 24 | 24 | 0 | 0 | 24 |
| NotificationService.Tests | 31 | 37 | 0 | 0 | 37 |
| SkillService.Tests | 22 | 30 | 0 | 0 | 30 |
| StudentService.Tests | 14 | 14 | 0 | 0 | 14 |
| **Total** | **174** | **188** | **0** | **0** | **188** |

## Coverage (line coverage per service, from coverlet/opencover)

| Service | Lines covered | Lines total | Coverage |
|---|---|---|---|
| AcademicService | 197 | 380 | 51.8% |
| AssessmentService | 216 | 579 | 37.3% |
| CourseService | 143 | 501 | 28.5% |
| GoalPlannerService | 291 | 740 | 39.3% |
| HabitService | 191 | 542 | 35.2% |
| NotificationService | 287 | 475 | 60.4% |
| SkillService | 186 | 331 | 56.2% |
| StudentService | 219 | 618 | 35.4% |
| **Overall** | **1730** | **4166** | **41.5%** |

Quality-gate coverage (authoritative) is reported by SonarCloud: https://sonarcloud.io/project/overview?id=AIU-SoftWave_Aspirra

## Pipeline & CI evidence

- GitHub Actions (`CI - Build, Test and Push to GHCR`): https://github.com/AIU-SoftWave/Aspirra/actions
- Local Jenkins (`aspirra-pm2`): Build #1 (`SUCCESS`, `4m 12s`) & Build #2 (`SUCCESS`, `19.0s`), 188/188 passed, 16 archived artifacts (see `docs/PM2/Part B — DevOps/README.md`).

## Reproduce

```bash
dotnet test Aspirra.slnx -c Release --settings coverlet.runsettings --collect:"XPlat Code Coverage" --results-directory artifacts/coverage --logger trx
```

Services without source code yet (12 of 20) have no executable tests; their test cases are marked **Planned**.
