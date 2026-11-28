# Smart Medical Insurance Prediction System

**Software Engineering — Phase 1 (Working Demo & GitHub Collaboration)**

## Team

| Team member | Planned feature ownership |
| --- | --- |
| يوسف طايع (Youssef Tayeaa) | Prediction, validation, integration coordination |
| شريف ياسر (Sherif Yasser) | SQLite database and prediction history |
| أحمد علي (Ahmed Ali) | Two-scenario comparison tool |
| محمود عاطف (Mahmoud Atef) | Dashboard and statistics |

**Important:** This table is the *planned allocation of work*. Actual contributions must be made by each student in their own GitHub account, using feature branches and pull requests. The prepared project files do not, by themselves, prove individual contributions.

## Project idea

The system estimates yearly medical insurance charges using a trained Machine Learning model. The first version was a simple prediction form. For the Software Engineering group project, we are turning it into an application with four working features:

1. **Prediction:** Enter age, sex, BMI, children, smoker status and region; validate the inputs; estimate yearly charges; save the result.
2. **History:** View the latest saved estimates in a local SQLite database.
3. **Comparison:** Compare two hypothetical profiles, showing both predictions and their difference.
4. **Dashboard:** Display the number and average of saved predictions, summary statistics and a chart by region.

The existing Polynomial Regression model comes from our earlier Machine Learning exercise. We are reusing it as a technical component, rather than claiming the entire model was newly developed for this course. Instructor approval should be obtained for reuse of earlier coursework.

## Technologies

- Python 3.11+
- Gradio 6.5.1 (web interface)
- Scikit-learn 1.8 (saved regression model)
- SQLite (local development database)
- Pandas and Matplotlib
- Pytest (basic automated tests)
- GitHub Issues, GitHub Projects, feature branches and pull requests for team collaboration

## Running the app

Extract the ZIP, open a terminal **in this folder**, then:

```bash
python -m pip install -r requirements.txt
python app.py
```

Open the localhost URL displayed in the terminal, usually **http://127.0.0.1:7860**.

To run the tests:

```bash
python -m pip install -r requirements-dev.txt
python -m pytest
```

On Windows, replace `python` with `py` if necessary.

The app automatically creates `data/predictions.db` on first launch. This local database is **not** tracked on GitHub.

## How to demonstrate Phase 1

1. Open **Predict**, change the customer profile and click **Predict & save**.
2. Open **History**, click **Refresh history**, and show that the new record appears.
3. Open **Compare**, enter two different cases and click **Compare scenarios**.
4. Open **Dashboard**, click **Refresh statistics**, and show the counters and chart.
5. Open the GitHub repository and show **Issues**, **Projects**, individual **branches**, meaningful **commits**, and **merged PRs from each member**.

A full script is in [`docs/DEMO_SCRIPT_AR.md`](docs/DEMO_SCRIPT_AR.md).

## Phase 1 deliverables and evidence

| Requirement from the teaching assistant | Where to demonstrate it |
| --- | --- |
| Working implementation/demo | `app.py`, four Gradio tabs and test run |
| GitHub Issues | Issues created from `docs/ISSUES_TO_CREATE.md` |
| GitHub Projects and scheduling | Board, backlog, assignees, `Todo / In Progress / Done`, priority, due date, estimates and milestones |
| Each team member contributes code | Actual commits and PRs made from the student's own GitHub account |
| Clear commit messages | Examples in `docs/GITHUB_WORKFLOW_AR.md` |
| Feature / bug-fix branches | Four feature branches plus any `fix/...` branches |
| Clean merging practices | PR reviews and merges into `main` |
| GitHub Actions (required in Phase 1) | `.github/workflows/python-tests.yml` with a successful hosted Actions run on push and PR |

**Not automatically completed by downloading this ZIP:** team registration/invitations, live Issues/Project board, GitHub Actions cloud runs, real individual commits/reviews/PRs. These need your GitHub accounts. The latest Phase 1 message explicitly requires automated testing via GitHub Actions. **Persistent live deployment** remains a Phase 2 requirement from the earlier message, not a requirement stated in the latest Phase 1 message.

## Directory structure

```text
app.py                                Gradio user interface and integration
insurance_app/predictor.py            Prediction and validation
insurance_app/storage.py              Database and history
insurance_app/comparison.py           Scenario comparison
insurance_app/analytics.py            Summary metrics and chart
best_insurance_model.joblib            Previously trained model
insurance.csv                         Original coursework dataset
Task1_Insurance_Regression_COMPLETED.ipynb   Original ML notebook
requirements.txt                      App dependencies
requirements-dev.txt                  Testing dependencies
tests/                                Unit and integration tests
docs/                                 Backlog, team plan, demo, workflow
.github/ISSUE_TEMPLATE/               GitHub issue templates
.github/workflows/python-tests.yml    CI tests on pushes and PRs
docs/PHASE1_SCHEDULE.csv              Task priority, due dates, estimates, owners
```

## Data, model, and limitations

The included `insurance.csv` is the public example dataset used in the earlier ML task. The target is `charges`. The model was fitted previously using an 80/20 split and cross-validation on the training portion; **this group project loads the saved model and does not retrain it on test data**.

The charges are estimates in the dataset's dollars, **not official insurance premiums**, medical advice or real insurance quotes. Hypothetical comparisons show model differences, not cause and effect. Use made-up profiles only. We have not implemented authentication; history is shared locally by anyone using the demo instance.

## What remains for Phase 2

Comprehensive testing, full SRS, the UML/architectural diagrams covered in lectures, full Scrum documentation, a deployment-capable CI/CD pipeline (beyond Phase 1 test-only CI), and a persistent live deployment. The group's Phase 2 design and hosting need to be decided separately.


## Phase 1 GitHub collaboration requirements (Nov 2026 update)

This package now includes `.github/workflows/python-tests.yml`, running pytest on pushes and pull requests. It is not proof of a live GitHub Actions run. The team must create the GitHub Projects board and real Issues, Milestones, assignments, Priority / Due date / Estimate fields, personal feature-branch commits and reviewed PRs. See `README_AR_START_HERE.md` and `docs/00_GITHUB_DESKTOP_STEP_BY_STEP_AR.md` for beginner instructions.
