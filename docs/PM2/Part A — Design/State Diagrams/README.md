# State Diagrams

One state diagram per PM2 scenario with meaningful lifecycle transitions. Invalid transitions must be explicit and must map to tests.

## Required files

- `01-goal-state.puml` — Ahmed — `#58` — done
- `plan-draft-state.puml` — Yomna — `#59` — done
- `habit-state.puml` — Mostafa — `#60` — done
- `skill-state.puml` — Arwa — `#61` — done
- `notification-state.puml` — Muhammed — `#62` — done

## Goal rules

Valid:

- `Active → Completed`
- `Completed → Completed` (idempotent)
- `Active → Archived`
- `Completed → Archived`
- `Archived → Active`

Invalid and rejected:

- `Archived → Completed`
- `Active → Restore`
- `Completed → Restore`
- missing goal (`404`)

## PlanDraft rules

Valid:

- `[*] → Draft` (`GeneratePlanAsync` with valid AI plan)
- `Draft → Draft` (`UpdateDraftAsync` with valid input)
- `Draft → Approved` (`ApproveAsync` when linked goal exists or is null)
- `Approved → Approved` (`ApproveAsync`, idempotent)
- `Draft → Discarded` (`DiscardAsync`)

Invalid and rejected:

- `Approved → UpdateDraftAsync` (`409 PLAN_NOT_EDITABLE`)
- AI error / empty milestones (`503 AI_UNAVAILABLE`)
- invalid AI plan or draft input (`400 PLAN_INVALID`)
- missing draft (`404 NOT_FOUND`) / missing linked goal (`404 GOAL_NOT_FOUND`)

## Rules

- Label transitions with events and guards.
- Mark invalid transitions and name the expected result.
- Every invalid transition has a test in `tests/AcademicService.Tests/` or the owning service's test project.
- Render and review the PNG before committing.
