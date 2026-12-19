# Collaboration Diagrams

One collaboration (communication) diagram per PM2 scenario. Show the same objects and messages as the sequence diagram, but in a structural layout with numbered messages.

## Required files

- `01-ahmed-complete-goal-collaboration.puml` — Ahmed — `#57` — done
- `generate-goal-plan-collaboration.puml` — Yomna — `#59` — done
- `complete-habit-collaboration.puml` — Mostafa — `#60` — done
- `add-skill-collaboration.puml` — Arwa — `#61` — done
- `deadline-reminders-collaboration.puml` — Muhammed — `#62` — done

## Rules

- Number messages in the same order as the sequence diagram.
- Label each link with the message and interface used.
- Do not add objects that are absent from the sequence diagram.
- Render and review the PNG before committing.

## Message → verify → test (Complete Goal)

| Message | Moq `Verify` | Test |
| --- | --- | --- |
| `GetByIdAsync("goal-1001")` | `GetByIdAsync` setup returns the goal | `CompleteGoal_FromActive_ReturnsCompleted` |
| `Complete()` | `UpdateAsync(goal, ...)` called exactly once | `CompleteGoal_FromActive_PersistsExactlyOnce` |
| `UpdateAsync(goal)` | `Times.Once` | `CompleteGoal_FromActive_PersistsExactlyOnce` |
| Archived → `Complete()` | `UpdateAsync` `Times.Never` | `CompleteGoal_FromArchived_DoesNotPersist` |
| Missing goal → 404 | `UpdateAsync` `Times.Never` | `CompleteGoal_MissingGoal_ThrowsNotFound` |

## Message → verify → test (Complete Habit + streak)

| Message | Moq `Verify` | Test |
| --- | --- | --- |
| `GetHabitAsync("habit-1")` | `GetHabitAsync` `Times.Once()` | `CompleteHabit_FirstCompletion_AddsLogAndRecalculatesStreak` |
| `GetLogAsync("habit-1", date)` | `GetLogAsync` `Times.Once()` | `CompleteHabit_FirstCompletion_AddsLogAndRecalculatesStreak` |
| `AddLogAsync(log)` | `AddLogAsync` `Times.Once()`; duplicate and existing-incomplete cases use `Times.Never()` | `CompleteHabit_FirstCompletion_AddsLogAndRecalculatesStreak`, `CompleteHabit_SameDayDuplicate_DoesNotAddAnotherLogOrIncrementStreak`, `CompleteHabit_IncompleteLog_UpdatesExistingLogWithoutAddingAnother` |
| Both `SaveChangesAsync()` calls | `SaveChangesAsync` `Times.Exactly(2)` for one completion | `CompleteHabit_FirstCompletion_AddsLogAndRecalculatesStreak` |
| `GetLogsAsync("habit-1")` | `GetLogsAsync` `Times.Once()` | `CompleteHabit_FirstCompletion_AddsLogAndRecalculatesStreak` |
| Missing habit → no subsequent repository calls | `GetLogAsync`, `AddLogAsync`, `GetLogsAsync`, and `SaveChangesAsync` `Times.Never()` | `CompleteHabit_MissingHabit_ReturnsNotFoundWithoutRepositoryWrites` |

## Message → verify → test (Add Skill)

| Message | Moq `Verify` | Test |
| --- | --- | --- |
| `1.2: GetByNameAsync("23101371", "SQL")` | `Times.Once` | `AddSkill_WithValidInput_SavesActiveSkillOnce` |
| `1.3 [no duplicate]: Activate()` | `AddAsync(It.Is<Skill>(s => s.Status == SkillStatus.Active))` | `AddSkill_WithValidInput_SavesActiveSkillOnce` |
| `1.4 [no duplicate]: AddAsync(sql)` | `Times.Once` | `AddSkill_WithValidInput_SavesActiveSkillOnce` |
| `1.5 [no duplicate]: SaveChangesAsync()` | `Times.Once` | `AddSkill_WithValidInput_SavesActiveSkillOnce` |
| Duplicate name → 409 | `AddAsync` / `SaveChangesAsync` `Times.Never` | `AddSkill_WhenDuplicateName_ReturnsDuplicateAndDoesNotPersist` |
| Missing / invalid field → 400 | `GetByNameAsync` `Times.Never` | `AddSkill_WithMissingOrInvalidField_IsRejectedBeforeRepository` |

## Message → verify → test (Generate Goal Plan)

| Message | Moq `Verify` | Test |
| --- | --- | --- |
| `1.2: GenerateAsync("Prepare for CSE454 final exam")` | `aiProvider.Verify(a => a.GenerateAsync(...), Times.Once)` | `GeneratePlan_WithValidAiPlan_CreatesDraftAndSavesOnce` |
| `1.6: AddAsync(draft)` | `repository.Verify(r => r.AddAsync(It.Is<PlanDraft>(d => d.Status == PlanStatus.Draft && d.GoalId == "goal-101")), Times.Once)` | `GeneratePlan_WithValidAiPlan_CreatesDraftAndSavesOnce` |
| `1.7: SaveChangesAsync()` | `repository.Verify(r => r.SaveChangesAsync(), Times.Once)` | `GeneratePlan_WithValidAiPlan_CreatesDraftAndSavesOnce` |
| AI exception / empty milestones → 503 `AI_UNAVAILABLE` | `AddAsync` / `SaveChangesAsync` `Times.Never` | `GeneratePlan_WhenAiThrows_ReturnsAiUnavailableAndDoesNotPersist`, `GeneratePlan_WhenAiReturnsEmptyMilestones_ReturnsAiUnavailableAndDoesNotPersist` |
| Blank milestone title / `DurationHours <= 0` → 400 `PLAN_INVALID` | `AddAsync` / `SaveChangesAsync` `Times.Never` | `GeneratePlan_WhenMilestoneTitleIsBlank_ReturnsPlanInvalidAndDoesNotPersist`, `GeneratePlan_WhenTaskDurationNonPositive_ReturnsPlanInvalidAndDoesNotPersist` |
| `2.2: GetByIdAsync("draft-101")` + `2.3: GoalExistsAsync("goal-101")` + `2.5: SaveChangesAsync()` | Each `Times.Once` | `Approve_DraftWithValidGoal_TransitionsToApprovedAndSavesOnce` |
| Idempotent re-approve (`Approved -> Approved`) → 200 | `GoalExistsAsync` / `SaveChangesAsync` `Times.Never` | `Approve_WhenAlreadyApproved_IsIdempotentWithoutExternalOrSaveCalls` |
| `3.2: GetByIdAsync("draft-101")` on `Approved` → 409 `PLAN_NOT_EDITABLE` | `GetByIdAsync` `Times.Once`, `SaveChangesAsync` `Times.Never` | `UpdateDraft_WhenApproved_ReturnsPlanNotEditableAndDoesNotSave` |
| Edit while in `Draft` → 200 | `GetByIdAsync` `Times.Once`, `SaveChangesAsync` `Times.Once` | `UpdateDraft_WhenDraft_UpdatesMilestonesAndSavesOnce` |

## Message → verify → test (Send Deadline Reminders)

| Message | Moq `Verify` | Test |
| --- | --- | --- |
| `1.2: GetDeadlinesAsync("student-1001", 1)` | `Times.Once` | `SendReminders_WhenEmailSucceeds_SavesSentNotification` |
| `1.3 [not completed]: AddAsync(reminder)` | `Times.Once` | `SendReminders_WhenEmailSucceeds_SavesSentNotification` |
| `1.4: SendAsync("student1001@aiu.edu.eg", subject, body)` | `Times.Once` | `SendReminders_WhenEmailSucceeds_SavesSentNotification` |
| `1.5 [email sent]: MarkSent(now)` | status `Sent`, `Attempts = 1` | `SendReminders_WhenEmailSucceeds_SavesSentNotification` |
| `1.6: SaveChangesAsync()` | `Times.Once` | `SendReminders_WhenEmailSucceeds_SavesSentNotification` |
| Email failed → `MarkFailed(now)` | `SaveChangesAsync` `Times.Once`, status `Failed` | `SendReminders_WhenEmailFails_SavesFailedNotification` |
| Completed deadline → no reminder | `AddAsync` / `SendAsync` `Times.Never` | `SendReminders_WithCompletedDeadline_SendsNothing` |
