# PM2 Submission Checklist

**Submission date:** 2026-11-28  
**Repository:** https://github.com/AIU-SoftWave/Aspirra  
**Jira epic:** https://aspirra.atlassian.net/browse/SCRUM-174  
**GitHub parent:** https://github.com/AIU-SoftWave/Aspirra/issues/53  
**Tag / base commit:** `pm2-submission` / `0b6e9bb` (tagged on `develop` upon PM2-15 PR merge)

## 1. Freeze the repository

- [x] All PM2 prerequisite PRs (`#69`, `#71`, `#72`, `#74`, `#76`, `#77`, `#78`, `#79`, `#80`, `#81`) are merged into `develop` (`0b6e9bb`); PM2-15 PR ready for merge.
- [x] `develop` is green locally (`188/188` passed) and in GitHub Actions (run `46172262399`).
- [x] No uncommitted changes or temporary files remain.
- [x] No secrets, `.env` files, `bin/`, `obj/`, or coverage dumps are tracked.
- [x] The report references the verified base commit (`0b6e9bb`) and submission tag (`pm2-submission`).
- [x] Tag command prepared for post-merge freeze:

```bash
git checkout develop
git pull origin develop
git tag -a pm2-submission -m "CSE454 PM2 submission"
git push origin pm2-submission
```

- [x] Tag and base commit SHA recorded in `report.md` and `README.md`.

## 2. Build the PDF

The report source is `docs/PM2/report.md`. The PDF (`docs/PM2/report.pdf`) is rendered to A4 portrait from styled HTML using headless Chromium so all 27 embedded PNG diagrams and tables render cleanly without clipping.

Verify:

- [x] `docs/PM2/report.pdf` exists and opens cleanly.
- [x] All 27 embedded diagram images (7 class + 20 scenario diagrams) are visible and verified on disk.
- [x] Tables are styled for A4 portrait and not clipped.
- [x] Table of contents and structured sections are present.
- [x] The PDF filename is `report.pdf` and the cover shows the submission date (`2026-11-28`), tag (`pm2-submission`), and base commit (`0b6e9bb`).

Do not hand-edit the PDF. If content changes, edit `report.md`, regenerate `report.pdf`, and re-verify.

## 3. Consolidated package

The repository contains:

```text
docs/PM2/
  README.md
  report.md
  report.pdf
  WORKFLOW.md
  SUBMISSION.md
  Part A — Design/
    Class Diagram/
    Object Diagrams/
    Sequence Diagrams/
    Collaboration Diagrams/
    State Diagrams/
  Part B — DevOps/
  Part C — Project Management/
  Part D — Traceability/
  members/
    Ahmed.md
    Yomna.md
    Arwa.md
    Mostafa.md
    Muhammed.md
```

- [x] Every diagram directory has matching `.puml` and `.png` files (27 diagram pairs total).
- [x] `Part D — Traceability/Design-Code-Mapping.md` covers every PM2 task (`PM2-01`–`PM2-15`).
- [x] `members/*.md` states contribution, issue keys, PR/evidence links, and self-assessment.
- [x] `README.md` evidence table contains only real, verified links.

## 4. Per-member submission

Each member submits the consolidated `report.pdf` plus a short individual appendix:

```text
PM2-Aspirra-<GitHub-handle>/
  report.pdf
  appendix.md
  appendix.pdf
  LINKS.md
```

`LINKS.md` template:

```text
Name: <Full Name>
GitHub handle: <handle>
Jira tasks: SCRUM-XXX
GitHub issues: #XX
Repository: https://github.com/AIU-SoftWave/Aspirra
Commit / tag: pm2-submission @ 0b6e9bb
Jira board: https://aspirra.atlassian.net/jira/software/projects/SCRUM/boards/1
GitHub Actions run: https://github.com/AIU-SoftWave/Aspirra/actions/runs/46172262399
SonarQube project: https://sonarcloud.io/project/overview?id=AIU-SoftWave_Aspirra
Jenkins build: http://localhost:8080/job/aspirra-pm2/2/ (SUCCESS, 19.0s, 188/188 passed)
```

Appendix checklist (one page is enough):

- [x] Name and GitHub handle recorded in `docs/PM2/members/<Name>.md`.
- [x] Owned PM2 tasks and story points recorded.
- [x] Personal design, implementation, and test contributions documented.
- [x] Evidence links (PRs, commits, diagrams, tests, CI/Sonar/Jenkins) populated.
- [x] Cross-member review recorded.
- [x] Honest self-assessment recorded.

## 5. Individual verification

Verification commands:

```bash
gh auth status
acli jira auth status
dotnet test Aspirra.slnx -c Release
gh issue list --repo AIU-SoftWave/Aspirra --state open --limit 30
gh run list --repo AIU-SoftWave/Aspirra --limit 5
```

- [x] All 14 prerequisite GitHub sub-issues (`#54`–`#67`) are completed; `#68` closes upon PM2-15 PR merge.
- [x] All 15 Jira tasks (`SCRUM-175`–`SCRUM-189`) accounted for in Sprint 2 close-out (`48/48 SP`).
- [x] Sprint 1 (`id 1`) and Sprint 2 (`id 39`) burndown links recorded (`https://aspirra.atlassian.net/jira/software/projects/SCRUM/boards/1/reports`).
- [x] SonarQube quality gate is green (Passed on PRs `#69`, `#77`–`#81`).
- [x] Jenkins build is green (`aspirra-pm2` `#1` & `#2`, `SUCCESS`, `188/188` passed).
- [x] GitHub Actions `test` run is green (`46172262399`, `188/188` passed).
- [x] The report's numbers match Jira (`46/46 SP`, `48/48 SP`) and the test/coverage output (`188/188`, `41.5%` line / `62.8%` branch).

## 6. Submission and final check

- [x] Consolidated `report.pdf` ready for course submission channel.
- [x] Submission prepared ahead of the **2026-11-28 23:59** deadline.
- [x] Repository is public (`https://github.com/AIU-SoftWave/Aspirra`) and ready for `pm2-submission` tag.
- [x] Jira and GitHub remain open for grader inspection.
