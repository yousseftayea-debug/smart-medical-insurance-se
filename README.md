# Smart Medical Insurance Prediction System

**CSCI313 Software Engineering — Phase 2 (Flask web app)**

A Flask website that estimates a person's yearly medical charges from six inputs, using a Polynomial Regression model trained earlier in our Machine Learning course. Registered users keep their own history, compare profiles and see a personal dashboard.

**Live app: https://youssef8joo.pythonanywhere.com** (create an account, then log in)

> Educational estimates from public US data. Not real insurance premiums and not medical advice. Use made-up profiles only.

## Team and features

Each member built two features, each on its own branch and pull request, merged into `main` in this order.

| Step | Feature | Owner | Issue | Status |
| --- | --- | --- | --- | --- |
| 1 | Move to Flask, Estimate page with what-ifs | Youssef Tayea (`yousseftayea-debug`) | #19 | Merged (PR #18) |
| 2 | Register, log in, log out, per-user history and CSV | Sherif Yasser (`sherif311`) | #20 | Merged (PR #27) |
| 3 | Compare two profiles | Ahmed Ali (`1AhmedAli1`) | #21 | Merged (PR #28) |
| 4 | Per-user dashboard; fix the 1,000-row limit | Mahmoud Atef (`Mxahmoud`) | #22, #12 | Merged (PR #29) |
| 5 | Real people like this in the data | Youssef Tayea | #23 | Merged (PR #30) |
| 6 | Account page, delete one / all estimates | Sherif Yasser | #24 | Merged (PR #32) |
| 7 | About the model page | Ahmed Ali | #25 | Merged (PR #34) |
| 8 | Typical range under each estimate | Mahmoud Atef | #26 | Merged (PR #35) |

## Run it locally

Python 3.11 is recommended (the saved model needs scikit-learn 1.8.0).

```bash
python -m pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000, register an account, then log in. On Windows use `py` instead of `python`.

The app creates `data/predictions.db` (SQLite) on first start. This file is not tracked by Git.

## Run the tests

```bash
python -m pip install -r requirements-dev.txt
python -m pytest -q
```

GitHub Actions runs the same suite on every push and pull request (see Deployment and CI/CD).

## Project structure

```text
app.py                     Flask application factory (create_app) and blueprint registration
routes/                    One file per page: predict, auth, history, account, compare, about, dashboard
templates/                 HTML templates; base.html is the shared layout
static/style.css           The one stylesheet
insurance_app/predictor.py Input validation, model prediction and what-ifs
insurance_app/similar.py   Real charges of similar people in insurance.csv
insurance_app/storage.py   SQLite storage for estimates
insurance_app/users.py     User accounts with salted password hashes
insurance_app/analytics.py Dashboard summary (SQL) and charts
insurance_app/comparison.py Compare two profiles
best_insurance_model.joblib The model trained in the ML course (loaded, never retrained)
insurance.csv              The public dataset the model was trained on
tests/                     Pytest unit and page tests
docs/                      Planning, Scrum notes and design documents
```

## Documents

- Software Requirements Specification: [`docs/SRS.md`](docs/SRS.md)
- UML diagrams (use case, sequence, class, activity, state, ER, deployment): [`docs/diagrams/`](docs/diagrams/README.md)
- Architecture: [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md) · Technical notes: [`docs/TECHNICAL.md`](docs/TECHNICAL.md) · Milestones: [`docs/MILESTONES.md`](docs/MILESTONES.md)
- Scrum notes: [`docs/SCRUM_NOTES.md`](docs/SCRUM_NOTES.md)

## Deployment and CI/CD

- **Live:** https://youssef8joo.pythonanywhere.com, hosted on PythonAnywhere (free plan, Python 3.11, WSGI).
- **Pipeline** (`.github/workflows/python-tests.yml`): every push and pull request runs the **test** job (pytest). On a push to `main`, the **deploy** job runs only after the tests pass: it uploads the app files through the PythonAnywhere API and reloads the site.
- The API token is the repository secret `PA_API_TOKEN`; it is never stored in the code.
- If `requirements.txt` changes, install the packages once in a PythonAnywhere console: `~/venv/bin/pip install -r ~/smart-medical-insurance-se/requirements.txt`.

## Limitations

- The model was trained on a public US dataset; estimates do not reflect Egyptian or current prices.
- The model uses sex as an input, which real US health insurance pricing may not do (ACA).
- What-ifs come from a model with interaction terms, so their differences do not add up and do not show cause and effect.
- SQLite is a single file on the server; the free PythonAnywhere site must be renewed once a month and is not meant for real users.
