# Four members — feature ownership and real contribution plan

Each student must understand, **personally develop or change**, test, and commit his own part in a separate feature branch. This document is a proposed allocation, **not a record of work already done by the students**.

## 1. يوسف طايع — team leader / prediction module

**Primary files:** `insurance_app/predictor.py`, prediction section in `app.py`, `tests/test_predictor.py`.

- Verify input encoding matches the saved model's exact feature list.
- Implement a validated customer profile summary in the prediction result and add a test (Issue P1-03).
- Test a valid and an invalid scenario.
- Own issue `FR-01/FR-02` and branch `feature/prediction-validation`.
- Suggested commit: `feat(prediction): improve customer input validation and messages`.

## 2. شريف ياسر — database / history

**Primary files:** `insurance_app/storage.py`, history section in `app.py`, `tests/test_storage.py`.

- Explain how SQLite records are stored and retrieved, and how `.gitignore` prevents uploading the `.db` file.
- Implement CSV download of the saved demo history with a test (Issue P1-04).
- Test saving and loading multiple predictions.
- Own issue `FR-03/FR-04` and branch `feature/sqlite-history`.
- Suggested commit: `feat(history): support exporting saved predictions`.

## 3. أحمد علي — comparison tool

**Primary files:** `insurance_app/comparison.py`, comparison section in `app.py`, `tests/test_comparison.py`.

- Explain why two estimates can differ and how the percentage change is computed.
- Implement a readable list of inputs changed between A and B with tests (Issue P1-06).
- Test identical and different profiles.
- Own issue `FR-05` and branch `feature/compare-scenarios`.
- Suggested commit: `feat(compare): clarify difference between scenario estimates`.

## 4. محمود عاطف — statistics dashboard

**Primary files:** `insurance_app/analytics.py`, dashboard section in `app.py`, `tests/test_analytics.py`.

- Explain how count/average/min/max are calculated from stored predictions.
- Implement a second chart of average predicted charges by smoker status with tests (Issue P1-08).
- Test empty and non-empty database states.
- Own issue `FR-06` and branch `feature/stats-dashboard`.
- Suggested commit: `feat(dashboard): add summary breakdown for demo predictions`.

## Shared team work

- Discuss acceptance criteria together and create/assign GitHub Issues.
- Each person uses their own GitHub account and opens a PR with a short test description.
- A *different* team member reviews each PR before merge.
- Ensure latest `main` runs `python -m pytest` and `python app.py`.
- Show an Issue, branch, commit and merged PR for each member in the Phase 1 evaluation.

**Do not** impersonate other members, rewrite `git author` fields to simulate work, or claim a supplied template is proof of completed collaboration. An actual GitHub Project Board, task movement and PR history must be created on GitHub itself.


**Phase 1 latest requirements:** GitHub Actions, and real project board fields `Priority`, `Due date`, `Estimate (hours)`, milestone; refer to `PHASE1_SCHEDULE.csv` and the updated beginner guide.
