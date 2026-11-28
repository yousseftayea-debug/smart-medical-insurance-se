# GitHub Issues الجاهزة — اعملوا Paste للعنوان والوصف

عند عمل كل Issue من Repo → Issues → New issue، عيّنوا صاحب المهمة، واربطوها بالبورد وMilestone، ثم في Project Table أدخلوا Priority/Estimate/Due date من `PHASE1_SCHEDULE.csv`.

## P1-01 — [Setup] Create team repo and invite collaborators
**Owner:** يوسف طايع | **Due:** 2026-11-28 | **Estimate:** 1h | **Priority:** High | **Milestone:** M1

**Description:** Create the new Software Engineering repository, invite all four real accounts, and verify all collaborators can clone it.
**Acceptance:** Repository has app.py at root; `.github/workflows/python-tests.yml` is committed; all invites accepted.

## P1-02 — [CI] Verify GitHub Actions tests on pushes and PRs
**Owner:** يوسف طايع | **Due:** 2026-11-28 | **Estimate:** 0.5h | **Priority:** High | **Milestone:** M1

**Description:** Verify the existing test workflow runs in GitHub Actions on push and pull_request; fix failures instead of marking this done.
**Acceptance:** Link to at least one successful CI run is posted in the Issue.

## P1-03 — [Prediction] Improve validation and explain result
**Owner:** يوسف طايع | **Due:** 2026-11-29 | **Estimate:** 1.5h | **Priority:** High | **Milestone:** M2

**Description:** Personally implement and test a useful prediction UI improvement: display the validated input summary alongside the charge estimate and make error messages clear.
**Acceptance:** Valid profiles show correct result and input summary; invalid profiles are rejected; pytest passes; personal branch + PR + review.

## P1-04 — [History] Export saved predictions as CSV
**Owner:** شريف ياسر | **Due:** 2026-11-29 | **Estimate:** 2h | **Priority:** High | **Milestone:** M2

**Description:** Personally add a CSV export for the locally stored demo prediction history, hook it into the History tab and write a unit test.
**Acceptance:** User can download CSV with correct header/row data; empty database handled; individual commits and reviewed PR.

## P1-05 — [History] Test multiple SQLite records and ordering
**Owner:** شريف ياسر | **Due:** 2026-11-29 | **Estimate:** 1h | **Priority:** Medium | **Milestone:** M2

**Description:** Verify records are saved through parameterized SQL, newest first. Tests must use a temporary DB; local .db files are ignored by git.
**Acceptance:** A new/extended unit test and comments with test results.

## P1-06 — [Comparison] Explain which fields changed
**Owner:** أحمد علي | **Due:** 2026-11-29 | **Estimate:** 2h | **Priority:** High | **Milestone:** M2

**Description:** Personally add a readable list of customer fields changed from Scenario A to Scenario B. Show this alongside the predicted difference. Never claim the comparison proves causality.
**Acceptance:** The correct changed fields appear; identical profiles show 'No input differences'; personal unit test and reviewed PR.

## P1-07 — [Comparison] Extend edge-case tests
**Owner:** أحمد علي | **Due:** 2026-11-29 | **Estimate:** 1h | **Priority:** Medium | **Milestone:** M2

**Description:** Add tests for identical profiles, changed BMI, and invalid Scenario B. Document expected percent behavior when baseline is zero.
**Acceptance:** Green test output; test commit from Ahmed's account.

## P1-08 — [Dashboard] Add comparison by smoker status
**Owner:** محمود عاطف | **Due:** 2026-11-29 | **Estimate:** 2h | **Priority:** High | **Milestone:** M2

**Description:** Personally add a second chart showing mean predicted charges grouped by smoker yes/no from demo SQLite records. Display the chart in Dashboard and add a test.
**Acceptance:** Both regional and smoker charts render; empty input handled; individual PR reviewed.

## P1-09 — [Dashboard] Handle empty history clearly
**Owner:** محمود عاطف | **Due:** 2026-11-29 | **Estimate:** 1h | **Priority:** Medium | **Milestone:** M2

**Description:** Improve the Dashboard empty state when no predictions have been saved, and test that it never crashes or misleads the user.
**Acceptance:** Clear empty-state text and passing test.

## P1-10 — [Integration] Test all four features together
**Owner:** all four | **Due:** 2026-11-30 | **Estimate:** 1.5h | **Priority:** High | **Milestone:** M2

**Description:** On current main, open every tab, save a prediction, refresh history and dashboard, compare two profiles, and run full pytest suite.
**Acceptance:** Evidence/screenshot with real code and successful Actions run. Every member adds a test note or comment.

## P1-11 — [Demo] Rehearse live GitHub and Gradio walkthrough
**Owner:** all four | **Due:** 2026-11-30 | **Estimate:** 1h | **Priority:** High | **Milestone:** M2

**Description:** Rehearse showing app, board, assignees/status/priority/dates/estimates, one bug issue, 4 real PRs, CI and commits by each member.
**Acceptance:** Every student can explain personal code, issue and PR; app launches locally.

## P1-12 — [Bug investigation] Dashboard summary uses at most 1000 saved rows
**Owner:** محمود عاطف | **Due:** 2026-12-01 | **Estimate:** 1h | **Priority:** Low | **Milestone:** M2

**Description:** The current `get_summary()` calls `get_history(limit=1000)`. Investigate the potential mismatch between 'total saved records' and the displayed count after 1001 rows. This is a real code limitation; mark it as backlog until verified rather than asserting it was already fixed.
**Expected:** Count/averages reflect all records, or documentation states the last-1000 limitation.
**Actual from code inspection:** Summaries are capped at 1000 rows. Add a reproducing test before closing.

> **التواريخ والتقديرات اقتراحات** مبنية على فترة التقييم 28 نوفمبر–3 ديسمبر. عدلوها بناء على يوم لابكم الحقيقي. لا تقولوا إن Issues اتعملت إلا لما تظهر في GitHub.
