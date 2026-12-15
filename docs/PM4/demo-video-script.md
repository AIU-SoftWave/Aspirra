# PM4 Final Demo Video Production Kit & Live CLI Runbook

**Project:** Aspirra — Student Success & Career Planner (CSE454, Alamein International University)  
**Issues:** `#100` (PM4-03 Assembly, DevOps & Ahmed), `#96` (PM4-04 Yomna), `#97` (PM4-05 Mostafa), `#98` (PM4-06 Arwa), `#99` (PM4-07 Muhammed)  
**Rubric Target:** Part B — Final Demo Video with CI/CD (**50 marks**, **10:00 maximum**)  
**Submission Deadline:** **19 December 2026, 23:59**  
**Total Scripted Runtime:** **09:40** (20-second buffer under the `10:00` hard cap)

---

## 1. Timed Run-of-Show (`09:40` Total)

| Segment | Timecode | Duration | Owner | GitHub Issue | Scope & Deliverables Covered |
| --- | --- | --- | --- | --- | --- |
| **0. Intro & Architecture** | `00:00 – 00:30` | `0:30` | Ahmed (`@AbooSalh`) | `#100` | Problem statement, 20-service modular monolith, isolated PostgreSQL schemas, team split |
| **1. Core Academic Stack** | `00:30 – 02:20` | `1:50` | Ahmed (`@AbooSalh`) | `#100` | Code + live E2E: `student-service`, `academic-service`, `course-service`, `assessment-service` |
| **2. Goal & Planning Stack** | `02:20 – 03:30` | `1:10` | Yomna (`@yomnaElmenawy`) | `#96` | Code + live E2E: `goal-planner-service` (`MockAIProvider` + `HttpGoalClient`) + planned planning services |
| **3. Habits & Coaching Stack** | `03:30 – 04:40` | `1:10` | Mostafa (`@Mostafa-abozead`) | `#97` | Code + live E2E: `habit-service` (streaks & goal linking) + planned analytics/prediction/AI coach services |
| **4. Career & Skill Stack** | `04:40 – 05:45` | `1:05` | Arwa (`@ArwaMohey`) | `#98` | Code + live E2E: `skill-service` (Technical/Soft CRUD & validation) + planned career/portfolio/job-prep services |
| **5. Notifications & Platform Stack** | `05:45 – 06:55` | `1:10` | Muhammed (`@muhammedhanii`) | `#99` | Code + live E2E: `notification-service` (`HttpAssessmentClient` + `LoggingEmailGateway`) + planned dashboard/study-group/admin services |
| **6. Live CI/CD → AWS EC2** | `06:55 – 08:25` | `1:30` | Ahmed (`@AbooSalh`) | `#100`, `#87` | Live commit → `.github/workflows/ci.yml` (`test` + xUnit/Moq → `sonar` SonarCloud gate → `docker` 8 GHCR images) → **`production` manual approval** → AWS EC2 `docker-compose.prod.yml` + `/health` |
| **7. Live Kubernetes & Monitoring** | `08:25 – 09:40` | `1:15` | Ahmed (`@AbooSalh`) | `#100`, `#86`, `#90` | Minikube `aspirra` pods/probes, `kubectl scale` (`1→3→1`), rolling update (`:v1.0→:v1.1`), `kubectl rollout undo`, Prometheus & Grafana `Aspirra Cluster & Services Overview` + `AspirraServiceDown` firing alert & recovery |

### Time Budget Summary by Member

| Member | GitHub Handle | Budget | Issues |
| --- | --- | --- | --- |
| Ahmed Mohamed Ahmed | `@AbooSalh` | `05:05` (`0:30` + `1:50` + `1:30` + `1:15`) | `#100` (`#86`, `#87`, `#90`) |
| Yomna Mohamed Fekry | `@yomnaElmenawy` | `01:10` | `#96` |
| Mostafa Khamis Abozead | `@Mostafa-abozead` | `01:10` | `#97` |
| Arwa Mohey Hamdy | `@ArwaMohey` | `01:05` | `#98` |
| Muhammed Hany Hamdy | `@muhammedhanii` | `01:10` | `#99` |
| **Total** | **5 members** | **`09:40`** (`<= 10:00`) | **`#96`–`#100`** |

---

## 2. Service & Port Reference Matrix

All 8 implemented .NET 10 services expose `GET /health` (`{"status":"healthy"}`) on container port `8080`, mapped to host ports `5011`–`5018` in `docker-compose.yml` and `docker-compose.prod.yml`. The remaining 12 logical services have `Dockerfile` scaffolds under `src/Services/<ServiceName>/Dockerfile` and are documented as planned sprint increments.

| Member | Implemented Service (`src/Services/`) | Host Port | PostgreSQL Schema | Planned Scaffold Services (`Dockerfile` only) |
| --- | --- | --- | --- | --- |
| Ahmed (`@AbooSalh`) | `StudentService` (`student-service`) | `5011` | `student` | — (all 4 implemented) |
| Ahmed (`@AbooSalh`) | `AcademicService` (`academic-service`) | `5012` | `academic` | — |
| Ahmed (`@AbooSalh`) | `CourseService` (`course-service`) | `5013` | `course` | — |
| Ahmed (`@AbooSalh`) | `AssessmentService` (`assessment-service`) | `5014` | `assessment` | — |
| Yomna (`@yomnaElmenawy`) | `GoalPlannerService` (`goal-planner-service`) | `5015` | `goal_planner` | `StudyPlannerService`, `SchedulingService`, `AdaptationService` |
| Mostafa (`@Mostafa-abozead`) | `HabitService` (`habit-service`) | `5016` | `habit` | `AnalyticsService`, `PredictionService`, `AICoachService` |
| Muhammed (`@muhammedhanii`) | `NotificationService` (`notification-service`) | `5017` | `notification` | `DashboardService`, `StudyGroupService`, `AdministrationService` |
| Arwa (`@ArwaMohey`) | `SkillService` (`skill-service`) | `5018` | `skill` | `CareerService`, `PortfolioService`, `JobPreparationService` |

---

## 3. Pre-Recording Environment Setup (Run Before Hitting Record)

### 3.1 Option A — Live Stack on Local Docker Compose or AWS EC2 (`5011`–`5018`)

```bash
# Local Compose (development build from source):
docker compose up -d --build

# Or on AWS EC2 (production GHCR images):
docker compose -f docker-compose.prod.yml pull
docker compose -f docker-compose.prod.yml up -d --remove-orphans

# Verify all 8 services respond HTTP 200 on /health:
export BASE_HOST="127.0.0.1"   # Replace with <EC2_PUBLIC_IP> when hitting EC2 directly
for port in 5011 5012 5013 5014 5015 5016 5017 5018; do
  printf "Port %s -> " "$port"
  curl -fsS -w " (HTTP %{http_code})\n" "http://${BASE_HOST}:${port}/health"
done
```

### 3.2 Shared Demo Session Variables (Paste Once in Recording Terminal)

Every API segment below uses consistent IDs and dynamic future dates so `AcademicService` future-date validation and `NotificationService` (`1`–`30` day window) succeed on any recording day.

```bash
export BASE_HOST="127.0.0.1"   # Or EC2 public IP
export STUDENT_ID="demo-stu-101"
export GOAL_DUE=$(date -u -d "+14 days" +%F)
export ASSIGN_DUE=$(date -u -d "+2 days" +%F)
export EXAM_DATE=$(date -u -d "+5 days" +%F)
```

> **Note for individual member clips (`#96`–`#99`):** If Yomna or Muhammed records standalone on their own laptop without running Segment 1 first, start the stack with `docker compose up -d` and run the 2-line seed commands noted at the top of their segment so cross-service calls (`GoalPlannerService -> AcademicService` and `NotificationService -> AssessmentService`) resolve against real database rows.

---

## 4. Segment-by-Segment Script & Copy-Paste Commands

---

### Segment 0: Intro & Architecture Overview (`00:00 – 00:30`, 0:30) — Ahmed (`@AbooSalh`)

**On screen:** Repository root in VS Code (`README.md` / `Aspirra.slnx` / `docker-compose.prod.yml` side-by-side).

**Voice-over cue (~65 words):**
> "Welcome to the final demo of **Aspirra** — our AI-powered Student Success and Career Planner built for CSE454. Aspirra is structured as a 20-service modular monolith across five team members, with 8 implemented .NET 10 microservices backed by isolated PostgreSQL schemas and 12 container-scaffolded services. Today each member will walk through their service code and live endpoints, followed by our full CI/CD pipeline to AWS EC2, Kubernetes operations on Minikube, and Prometheus/Grafana monitoring."

---

### Segment 1: Core Academic Stack (`00:30 – 02:20`, 1:50) — Ahmed (`@AbooSalh`, `#100`)

**Owned Services:** `student-service` (`5011`), `academic-service` (`5012`), `course-service` (`5013`), `assessment-service` (`5014`).

**Files to show on screen (`0:30`–`1:05`):**
1. `src/Services/StudentService/Controllers/ProfilesController.cs` — `POST/PUT/GET /api/profiles/{studentId}` and `/availability`.
2. `src/Services/AcademicService/Controllers/GoalsController.cs` + `Models/Goal.cs` — goal state machine (`Active` → `Completed` / `Archived` → `Active`) and future-date validation.
3. `src/Services/CourseService/Services/CourseService.cs` (`GetCourseProgressAsync`) — cross-service HTTP call via `IAssessmentClient` (`Services__AssessmentService`).
4. `src/Services/AssessmentService/Controllers/AssignmentsController.cs` & `ExamsController.cs`.

**Voice-over cue (code):**
> "I own the four foundational academic services. `StudentService` manages profiles and weekly time slots. `AcademicService` enforces goal lifecycle transitions and future target dates in its `academic` schema. `AssessmentService` tracks assignments and upcoming exams, and `CourseService` calls `AssessmentService` over HTTP via `HttpAssessmentClient` to compute real-time course progress."

**Live E2E commands (`1:05`–`2:20`):**

```bash
# 1. StudentService (5011) — Create profile with availability slot & fetch it
curl -sS -X POST "http://${BASE_HOST}:5011/api/profiles/${STUDENT_ID}" \
  -H "Content-Type: application/json" \
  -d '{
    "academicLevel": "Senior",
    "major": "Computer Science",
    "interests": ["Distributed Systems", "Cloud DevOps"],
    "skills": ["C#", "Docker"],
    "careerInterests": ["Backend Engineer"],
    "availability": [
      { "dayOfWeek": "Monday", "startTime": "18:00:00", "endTime": "20:00:00" }
    ]
  }' | jq .

curl -sS "http://${BASE_HOST}:5011/api/profiles/${STUDENT_ID}/availability" | jq .

# 2. AcademicService (5012) — Create an active academic goal
GOAL_ID=$(curl -sS -X POST "http://${BASE_HOST}:5012/api/goals" \
  -H "Content-Type: application/json" \
  -d "{
    \"studentId\": \"${STUDENT_ID}\",
    \"title\": \"Master Kubernetes and CI/CD\",
    \"description\": \"Complete CSE454 PM4 delivery\",
    \"targetDate\": \"${GOAL_DUE}\",
    \"priority\": \"High\"
  }" | tee /dev/stderr | jq -r '.goalId')
echo "GOAL_ID=${GOAL_ID}"

# 3. CourseService (5013) — Add a course
COURSE_ID=$(curl -sS -X POST "http://${BASE_HOST}:5013/api/courses" \
  -H "Content-Type: application/json" \
  -d "{
    \"studentId\": \"${STUDENT_ID}\",
    \"name\": \"Advanced Software Engineering\",
    \"code\": \"CSE454\",
    \"instructor\": \"Dr. Ahmed\",
    \"semester\": \"Fall 2026\",
    \"credits\": 3,
    \"weeklyWorkloadHours\": 6
  }" | tee /dev/stderr | jq -r '.courseId')
echo "COURSE_ID=${COURSE_ID}"

# 4. AssessmentService (5014) — Add 2 assignments + 1 upcoming exam, complete 1 assignment
ASSIGN_1=$(curl -sS -X POST "http://${BASE_HOST}:5014/api/assignments" \
  -H "Content-Type: application/json" \
  -d "{
    \"title\": \"PM3 Kubernetes & Monitoring\",
    \"courseId\": \"${COURSE_ID}\",
    \"studentId\": \"${STUDENT_ID}\",
    \"description\": \"Deploy Minikube & Prometheus\",
    \"dueDate\": \"${ASSIGN_DUE}\",
    \"priority\": \"High\"
  }" | jq -r '.assignmentId')

curl -sS -X PATCH "http://${BASE_HOST}:5014/api/assignments/${ASSIGN_1}/status" \
  -H "Content-Type: application/json" \
  -d '{"status": "Completed"}' | jq '{assignmentId, title, status}'

curl -sS -X POST "http://${BASE_HOST}:5014/api/exams" \
  -H "Content-Type: application/json" \
  -d "{
    \"title\": \"CSE454 Final Exam\",
    \"courseId\": \"${COURSE_ID}\",
    \"studentId\": \"${STUDENT_ID}\",
    \"examDate\": \"${EXAM_DATE}\",
    \"examTime\": \"10:00:00\",
    \"location\": \"Hall B2\",
    \"preparationReminderDays\": 3
  }" | jq '{examId, title, examDate, location}'

# 5. Cross-service verification: CourseService queries AssessmentService for progress
curl -sS "http://${BASE_HOST}:5013/api/courses/${COURSE_ID}/progress" | jq .
```

**Voice-over cue (live output):**
> "We created the student profile, added a high-priority goal (`GOAL_ID`), registered `CSE454`, completed one assignment, and scheduled the final exam. Calling `/api/courses/{courseId}/progress` on `CourseService` fetches assignments from `AssessmentService` and reports the completed item."

---

### Segment 2: Goal & Planning Stack (`02:20 – 03:30`, 1:10) — Yomna (`@yomnaElmenawy`, `#96`)

**Owned Services:** `goal-planner-service` (`5015`), plus planned scaffolds `study-planner-service`, `scheduling-service`, `adaptation-service`.

**Files to show on screen (`0:00`–`0:25` of segment):**
1. `src/Services/GoalPlannerService/Controllers/PlansController.cs` — `POST /api/plans/generate`, `PUT /api/plans/{draftId}`, `POST /api/plans/{draftId}/approve`, `GET /api/plans/tasks`.
2. `src/Services/GoalPlannerService/Services/GoalPlannerService.cs` & `MockAIProvider.cs` — generates editable `PlanDraft` milestones/tasks and verifies `GoalId` against `academic-service` via `IGoalClient` before approval.
3. Briefly mention `src/Services/StudyPlannerService/Dockerfile`, `SchedulingService/Dockerfile`, `AdaptationService/Dockerfile` as the next planned sprint services.

**Voice-over cue (code):**
> "I'm Yomna, owning `goal-planner-service` along with the `study-planner`, `scheduling`, and `adaptation` service scaffolds. In `GoalPlannerService`, `POST /api/plans/generate` calls `IAIProvider` to create an editable `PlanDraft` with milestones and tasks. Students can edit the draft before approving it, and `ApproveAsync` verifies the linked goal in `academic-service` via `HttpGoalClient`."

**Standalone seed (only if Yomna is recording independently without Segment 1):**
```bash
export BASE_HOST="127.0.0.1" STUDENT_ID="demo-stu-101"
export GOAL_DUE=$(date -u -d "+14 days" +%F)
GOAL_ID=$(curl -sS -X POST "http://${BASE_HOST}:5012/api/goals" -H "Content-Type: application/json" \
  -d "{\"studentId\":\"${STUDENT_ID}\",\"title\":\"Master Kubernetes\",\"targetDate\":\"${GOAL_DUE}\",\"priority\":\"High\"}" | jq -r '.goalId')
```

**Live E2E commands (`0:25`–`1:10` of segment):**

```bash
# 1. Generate AI plan draft linked to GOAL_ID
DRAFT_ID=$(curl -sS -X POST "http://${BASE_HOST}:5015/api/plans/generate" \
  -H "Content-Type: application/json" \
  -d "{
    \"studentId\": \"${STUDENT_ID}\",
    \"goalId\": \"${GOAL_ID}\",
    \"goalText\": \"Master Kubernetes and CI/CD\"
  }" | tee /dev/stderr | jq -r '.draftId')
echo "DRAFT_ID=${DRAFT_ID}"

# 2. Edit the draft (student keeps full control before approval)
curl -sS -X PUT "http://${BASE_HOST}:5015/api/plans/${DRAFT_ID}" \
  -H "Content-Type: application/json" \
  -d "{
    \"goalId\": \"${GOAL_ID}\",
    \"goalText\": \"Master Kubernetes, Helm & CI/CD\",
    \"milestones\": [
      {
        \"title\": \"Deploy and scale on Minikube\",
        \"deadline\": \"${GOAL_DUE}\",
        \"orderIndex\": 0,
        \"tasks\": [
          { \"title\": \"Apply K8s manifests & probes\", \"durationHours\": 3, \"deadline\": \"${GOAL_DUE}\", \"orderIndex\": 0 },
          { \"title\": \"Verify Prometheus alert rule\", \"durationHours\": 2, \"deadline\": \"${GOAL_DUE}\", \"orderIndex\": 1 }
        ]
      }
    ]
  }" | jq '{draftId, status, goalText, milestones: [.milestones[].title]}'

# 3. Approve plan (validates GOAL_ID in academic-service) & list approved tasks
curl -sS -X POST "http://${BASE_HOST}:5015/api/plans/${DRAFT_ID}/approve" | jq '{draftId, status}'
curl -sS "http://${BASE_HOST}:5015/api/plans/tasks?goalId=${GOAL_ID}" | jq .
```

---

### Segment 3: Habits & Coaching Stack (`03:30 – 04:40`, 1:10) — Mostafa (`@Mostafa-abozead`, `#97`)

**Owned Services:** `habit-service` (`5016`), plus planned scaffolds `analytics-service`, `prediction-service`, `ai-coach-service`.

**Files to show on screen (`0:00`–`0:25` of segment):**
1. `src/Services/HabitService/Controllers/HabitsController.cs` — `POST /api/habits`, `POST /api/habits/{habitId}/link-goal`, `POST /api/habits/{habitId}/complete`, `GET /api/habits/streaks`.
2. `src/Services/HabitService/Services/HabitService.cs` — `Daily`/`Weekly` frequency validation, completion log persistence, and `CalculateStreak`.
3. Briefly note `AnalyticsService/Dockerfile`, `PredictionService/Dockerfile`, `AICoachService/Dockerfile`.

**Voice-over cue (code):**
> "I'm Mostafa, responsible for `habit-service` alongside the `analytics`, `prediction`, and `ai-coach` scaffolds. `HabitService` validates `Daily` and `Weekly` habits, links them to academic goals, logs daily completions in the `habit` schema, and recalculates active streaks on each completion."

**Live E2E commands (`0:25`–`1:10` of segment):**

```bash
TODAY=$(date -u +%F)

# 1. Create a daily study habit
HABIT_ID=$(curl -sS -X POST "http://${BASE_HOST}:5016/api/habits" \
  -H "Content-Type: application/json" \
  -d "{
    \"studentId\": \"${STUDENT_ID}\",
    \"name\": \"Solve 2 LeetCode Problems\",
    \"frequency\": \"Daily\",
    \"goalTarget\": \"30 days\",
    \"reminderTime\": \"19:00:00\"
  }" | tee /dev/stderr | jq -r '.habitId')

# 2. Link habit to Ahmed's academic goal
curl -sS -X POST "http://${BASE_HOST}:5016/api/habits/${HABIT_ID}/link-goal" \
  -H "Content-Type: application/json" \
  -d "{\"goalId\": \"${GOAL_ID}\"}" | jq '{habitId, goalId, name}'

# 3. Complete the habit for today & inspect streaks
curl -sS -X POST "http://${BASE_HOST}:5016/api/habits/${HABIT_ID}/complete" \
  -H "Content-Type: application/json" \
  -d "{\"date\": \"${TODAY}\"}" | jq '{habitId, currentStreak, isActive}'

curl -sS "http://${BASE_HOST}:5016/api/habits/streaks?studentId=${STUDENT_ID}" | jq .
```

---

### Segment 4: Career & Skill Stack (`04:40 – 05:45`, 1:05) — Arwa (`@ArwaMohey`, `#98`)

**Owned Services:** `skill-service` (`5018`), plus planned scaffolds `career-service`, `portfolio-service`, `job-preparation-service`.

**Files to show on screen (`0:00`–`0:25` of segment):**
1. `src/Services/SkillService/Controllers/SkillsController.cs` — `POST /api/skills`, `GET /api/skills?studentId=...`, `GET /api/skills/{skillId}`.
2. `src/Services/SkillService/Services/SkillService.cs` — enforces `SkillType` (`Technical` | `Soft`), proficiency level `1`–`5`, and duplicate skill detection (`409 Conflict`).
3. Briefly note `CareerService/Dockerfile`, `PortfolioService/Dockerfile`, `JobPreparationService/Dockerfile`.

**Voice-over cue (code):**
> "I'm Arwa, owning `skill-service` and the `career`, `portfolio`, and `job-preparation` scaffolds. `SkillService` tracks technical and soft skills on a 1-to-5 proficiency scale in the `skill` schema, rejects invalid types or levels, and prevents duplicate skill entries per student."

**Live E2E commands (`0:25`–`1:05` of segment):**

```bash
# 1. Add a Technical skill and a Soft skill
SKILL_ID=$(curl -sS -X POST "http://${BASE_HOST}:5018/api/skills" \
  -H "Content-Type: application/json" \
  -d "{
    \"studentId\": \"${STUDENT_ID}\",
    \"name\": \"Kubernetes\",
    \"type\": \"Technical\",
    \"level\": 4
  }" | tee /dev/stderr | jq -r '.skillId')

curl -sS -X POST "http://${BASE_HOST}:5018/api/skills" \
  -H "Content-Type: application/json" \
  -d "{
    \"studentId\": \"${STUDENT_ID}\",
    \"name\": \"Technical Presentation\",
    \"type\": \"Soft\",
    \"level\": 5
  }" | jq '{skillId, name, type, level, status}'

# 2. List all skills for the student & fetch single skill by ID
curl -sS "http://${BASE_HOST}:5018/api/skills?studentId=${STUDENT_ID}" | jq .
curl -sS "http://${BASE_HOST}:5018/api/skills/${SKILL_ID}" | jq .
```

---

### Segment 5: Notifications & Platform Stack (`05:45 – 06:55`, 1:10) — Muhammed (`@muhammedhanii`, `#99`)

**Owned Services:** `notification-service` (`5017`), plus planned scaffolds `dashboard-service`, `study-group-service`, `administration-service`.

**Files to show on screen (`0:00`–`0:25` of segment):**
1. `src/Services/NotificationService/Controllers/NotificationsController.cs` — `POST /api/notifications/deadline-reminders`, `GET /api/notifications/{notificationId}`, `POST /api/notifications/{notificationId}/retry`.
2. `src/Services/NotificationService/Clients/HttpAssessmentClient.cs` & `Gateways/LoggingEmailGateway.cs` — queries `AssessmentService` (`GET api/assessments?studentId=...`), filters upcoming non-completed deadlines within `1`–`30` days, dispatches email reminders, and persists delivery attempts in the `notification` schema.
3. Briefly note `DashboardService/Dockerfile`, `StudyGroupService/Dockerfile`, `AdministrationService/Dockerfile`.

**Voice-over cue (code):**
> "I'm Muhammed, owning `notification-service` plus the `dashboard`, `study-group`, and `administration` scaffolds. When `POST /api/notifications/deadline-reminders` is triggered, `HttpAssessmentClient` pulls the student's upcoming assignments and exams from `assessment-service`, skips already-completed tasks, sends reminders via `IEmailGateway`, and records delivery status for retry support."

**Standalone seed (only if Muhammed is recording independently without Segment 1):**
```bash
export BASE_HOST="127.0.0.1" STUDENT_ID="demo-stu-101"
export EXAM_DATE=$(date -u -d "+5 days" +%F)
curl -sS -X POST "http://${BASE_HOST}:5014/api/exams" -H "Content-Type: application/json" \
  -d "{\"title\":\"CSE454 Final Exam\",\"courseId\":\"demo-cse454\",\"studentId\":\"${STUDENT_ID}\",\"examDate\":\"${EXAM_DATE}\",\"examTime\":\"10:00:00\",\"location\":\"Hall B2\"}" | jq .
```

**Live E2E commands (`0:25`–`1:10` of segment):**

```bash
# 1. Trigger deadline reminders for the next 7 days (queries assessment-service)
NOTIF_ID=$(curl -sS -X POST "http://${BASE_HOST}:5017/api/notifications/deadline-reminders" \
  -H "Content-Type: application/json" \
  -d "{
    \"studentId\": \"${STUDENT_ID}\",
    \"email\": \"student@aiu.edu.eg\",
    \"days\": 7
  }" | tee /dev/stderr | jq -r '.[0].notificationId')
echo "NOTIF_ID=${NOTIF_ID}"

# 2. Fetch the persisted notification record
curl -sS "http://${BASE_HOST}:5017/api/notifications/${NOTIF_ID}" | jq '{notificationId, assessmentId, subject, status, attempts, sentAt}'

# 3. Show LoggingEmailGateway dispatch in container logs
docker logs --tail 15 aspirra-notification-service
```

---

### Segment 6: Live CI/CD Pipeline to AWS EC2 (`06:55 – 08:25`, 1:30) — Ahmed (`@AbooSalh`, `#100`, `#87`)

**Rubric Requirement:** *"CI/CD: a new commit passing through the full pipeline (build, tests, SonarQube, push to GHCR) until it is deployed on AWS EC2 after the manual approval."*

**Pre-Recording Check:**
- Confirm GitHub Environment `production` has **Required reviewers** enabled (`Settings -> Environments -> production`) and secrets `EC2_HOST`, `EC2_USER`, `EC2_SSH_KEY` configured.
- Confirm AWS EC2 instance is running (`./devops/aws/provision-ec2.sh` already provisioned Docker + ports `22`, `80`, `5011`–`5018`).
- Keep 3 browser tabs open: **GitHub Actions run list**, **SonarCloud `AIU-SoftWave_Aspirra` dashboard**, and **GitHub Packages (GHCR)**.

**Live Actions & Commands:**

1. **Briefly show `.github/workflows/ci.yml` & `Jenkinsfile` (`0:00`–`0:15`):** Point out `test` → `sonar` (`/d:sonar.qualitygate.wait=true`) → `docker` (8-service GHCR matrix) → `deploy-ec2` (`environment: production` manual approval gate), plus matching `Manual Approval` & `Deploy to AWS EC2` stages in `Jenkinsfile`.
2. **Push a real commit to `develop` to trigger `.github/workflows/ci.yml` (`0:15`–`0:30`):**

```bash
# Ensure local build & tests pass before pushing:
dotnet test Aspirra.slnx -c Release --settings coverlet.runsettings \
  --collect:"XPlat Code Coverage" --results-directory artifacts/coverage

# Make a small verifiable commit on develop (e.g., demo release note in README or docs) and push:
git checkout develop
git commit --allow-empty -m "chore(demo): trigger PM4 CI/CD pipeline to AWS EC2"
git push origin develop
```

3. **Watch Pipeline Stages in GitHub Actions (`0:30`–`0:55`, speed up waiting gaps 4x–8x in post-edit while keeping total segment <= `1:30`):**
   - `test`: `dotnet restore`, `dotnet build`, `dotnet test Aspirra.slnx` (xUnit + Moq + Coverlet OpenCover upload).
   - `sonar`: `dotnet sonarscanner begin /k:"AIU-SoftWave_Aspirra" /o:"aboosalh" /d:sonar.qualitygate.wait=true` → show SonarCloud dashboard green Quality Gate.
   - `docker`: 8 matrix jobs pushing `ghcr.io/aiu-softwave/aspirra/<service>:latest` and `:<sha>`.
4. **Manual Approval Gate (`0:55`–`1:10`):**
   - Show `deploy-ec2` paused with **"Waiting for review"** (`environment: production`).
   - Click **Review deployments** → check `production` → enter comment `"Approved for PM4 final demo"` → click **Approve and deploy**.
5. **Post-Deploy Verification on AWS EC2 (`1:10`–`1:30`):**
   - Show `deploy-ec2` completing `docker compose -f docker-compose.prod.yml pull && up -d` and passing `/health` on ports `5011`–`5018`.
   - Run live verification from local terminal against `<EC2_HOST>`:

```bash
export EC2_HOST="<EC2_PUBLIC_IP>"
for port in 5011 5012 5013 5014 5015 5016 5017 5018; do
  printf "EC2 :%s/health -> " "$port"
  curl -fsS -w " (HTTP %{http_code})\n" "http://${EC2_HOST}:${port}/health"
done
```

---

### Segment 7: Live Kubernetes & Monitoring (`08:25 – 09:40`, 1:15) — Ahmed (`@AbooSalh`, `#100`, `#86`, `#90`)

**Rubric Requirement:** *"The Kubernetes scaling, rolling update and rollback, and the monitoring dashboard."*

**Pre-Recording Check (before hitting record):**
- Minikube running with both `aspirra` (`k8s/`) and `monitoring` (`k8s/monitoring/`) stacks healthy, and `:v1.1` image already tagged/loaded so rolling update completes in ~10 seconds on camera:
  ```bash
  docker tag aspirra/academic-service:v1.0 aspirra/academic-service:v1.1
  minikube image load aspirra/academic-service:v1.1
  ```
- Port-forwards running in background terminals:
  ```bash
  kubectl port-forward svc/prometheus 9090:9090 -n monitoring --address 127.0.0.1 &
  kubectl port-forward svc/grafana 3000:3000 -n monitoring --address 127.0.0.1 &
  ```
- Browser tabs ready at `http://127.0.0.1:9090/alerts` (Prometheus Alerts) and `http://127.0.0.1:3000/d/aspirra-overview` (`Aspirra Cluster & Services Overview`, `now-5m`, `10s` auto-refresh).

**Live Kubernetes & Monitoring Commands (`0:00`–`1:15` of segment):**

```bash
# 1. Show healthy cluster state (9 pods in aspirra + 3 pods in monitoring)
kubectl get pods,deployments -n aspirra
kubectl get pods,svc -n monitoring

# 2. Scaling: academic-service 1 -> 3 -> 1
kubectl scale deployment/academic-service --replicas=3 -n aspirra
kubectl rollout status deployment/academic-service -n aspirra --timeout=120s
kubectl get pods -l app=academic-service -n aspirra
kubectl scale deployment/academic-service --replicas=1 -n aspirra

# 3. Rolling update (:v1.0 -> :v1.1) & Rollback (:v1.1 -> :v1.0)
kubectl set image deployment/academic-service academic-service=aspirra/academic-service:v1.1 -n aspirra
kubectl rollout status deployment/academic-service -n aspirra --timeout=120s
kubectl describe deployment/academic-service -n aspirra | grep Image

kubectl rollout undo deployment/academic-service -n aspirra
kubectl rollout status deployment/academic-service -n aspirra --timeout=120s
kubectl describe deployment/academic-service -n aspirra | grep Image

# 4. Trigger AspirraServiceDown alert in Prometheus & Grafana (for: 30s)
kubectl scale deployment/skill-service --replicas=0 -n aspirra
# Wait ~40s (speed up wait in edit if needed): show Prometheus /alerts -> AspirraServiceDown FIRING
# and Grafana panel "Firing Alerts (AspirraServiceDown)" = 1, "Aspirra Services Up" = 7
curl -sS http://127.0.0.1:9090/api/v1/alerts | jq '.data.alerts[] | {alertname: .labels.alertname, service: .labels.service, state}'

# 5. Restore skill-service & confirm recovery (8/8 up, 0 alerts)
kubectl scale deployment/skill-service --replicas=1 -n aspirra
kubectl rollout status deployment/skill-service -n aspirra --timeout=90s
```

**Closing Voice-over Cue (`09:30`–`09:40`):**
> "All 8 services are back to 8 out of 8 healthy on Grafana with zero active alerts. Thank you for watching our Aspirra CSE454 final delivery."

---

## 5. Recording, Audio & Assembly Guidelines

### 5.1 Video & Audio Standards (For All 5 Members)

| Setting | Requirement |
| --- | --- |
| **Resolution & Frame Rate** | `1920x1080` (1080p), `30 fps` or `60 fps`, `MP4 (H.264 + AAC)` |
| **Font Size on Camera** | Terminal `>= 15 pt` (high-contrast dark theme); VS Code editor zoom `>= 14 pt` |
| **Pacing** | ~130–145 words per minute; pause 1 second before/after switching windows so cuts stay clean |
| **Audio** | Clear English voice-over, minimal room echo, normalized speech (no background music) |
| **Speed-up Policy** | Only speed up passive CI/CD or `kubectl` wait intervals (`4x–8x` with an on-screen label); keep all code walkthroughs and voice-over at `1x` |
| **Hard Time Cap** | Every clip must respect its segment budget in Section 1 so the assembled file is **strictly `<= 10:00`** |

### 5.2 Member Handover Checklist (`#96`–`#100`)

- [ ] **`#96` — Yomna (`@yomnaElmenawy`):** Record Segment 2 (`<= 1:10`, 1080p MP4) covering `goal-planner-service` + scaffolds; upload raw clip to shared Drive/Discord and comment on `#96`.
- [ ] **`#97` — Mostafa (`@Mostafa-abozead`):** Record Segment 3 (`<= 1:10`, 1080p MP4) covering `habit-service` + scaffolds; upload raw clip and comment on `#97`.
- [ ] **`#98` — Arwa (`@ArwaMohey`):** Record Segment 4 (`<= 1:05`, 1080p MP4) covering `skill-service` + scaffolds; upload raw clip and comment on `#98`.
- [ ] **`#99` — Muhammed (`@muhammedhanii`):** Record Segment 5 (`<= 1:10`, 1080p MP4) covering `notification-service` + scaffolds; upload raw clip and comment on `#99`.
- [ ] **`#100` — Ahmed (`@AbooSalh`):** Record Segments 0, 1, 6, 7 (`<= 5:05`), normalize audio and concatenate all 5 members' clips (`<= 10:00`), upload final video, and verify link accessibility in incognito browser.

### 5.3 Assembly Commands (FFmpeg Reference for Ahmed)

```bash
# 1. Re-encode/normalize each raw clip to uniform 1080p30 H.264/AAC before concat:
#    ffmpeg -i raw.mp4 -vf "scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2,fps=30" \
#      -c:v libx264 -preset medium -crf 20 -c:a aac -ar 48000 -ac 2 -af "loudnorm=I=-16:TP=-1.5:LRA=11" seg_N.mp4

# 2. Concatenate segments listed in segments.txt:
cat <<'EOF' > segments.txt
file 'seg0_intro.mp4'
file 'seg1_ahmed_services.mp4'
file 'seg2_yomna_goal_planner.mp4'
file 'seg3_mostafa_habit.mp4'
file 'seg4_arwa_skill.mp4'
file 'seg5_muhammed_notification.mp4'
file 'seg6_cicd_ec2.mp4'
file 'seg7_k8s_monitoring.mp4'
EOF
ffmpeg -f concat -safe 0 -i segments.txt -c copy aspirra-pm4-final-demo.mp4

# 3. Verify total duration is strictly <= 600.0 seconds (10:00):
ffprobe -v error -show_entries format=duration -of default=noprint_wrappers=1:nokey=1 aspirra-pm4-final-demo.mp4
```

---

## 6. Final Release & Canvas Submission Checklist (Before 19 December 2026, 23:59)

Per `CSE454_Project_4_PM4_Final_Delivery-3.docx`, **every team member** must submit individually on Canvas before **19 December 2026, 23:59** (no late submissions):

- [ ] **GitHub Repository Link:** `https://github.com/AIU-SoftWave/Aspirra` (final `README.md` updated via `#95` with architecture diagrams, run guides, CI/CD stages, sprint burndown/velocity, Jira board link, and demo video link).
- [ ] **Tagged Release `v1.0.0` + Source Zip (`#94`):** Tag `v1.0.0` on `main` after final PRs merge, publish the GitHub Release, and download the `Aspirra-1.0.0.zip` source archive for Canvas upload.
- [ ] **Demo Video Link (`#100`):** Uploaded to YouTube (Unlisted) or Google Drive ("Anyone with the link can view"), verified playable in an incognito window without sign-in, runtime strictly `<= 10:00`.
- [ ] **Canvas Submission (All 5 Members):** Each of Ahmed, Yomna, Mostafa, Arwa, and Muhammed submits:
  1. GitHub repository URL
  2. `v1.0.0` release source `.zip` file
  3. Demo video URL
- [ ] **Close PM4 Issues:** Post evidence comments and close `#96`, `#97`, `#98`, `#99`, `#100` (and `#94`, `#95`, `#101`) once delivered.
