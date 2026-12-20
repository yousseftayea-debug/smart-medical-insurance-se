# Software Requirements Specification (SRS)

**Smart Medical Insurance Prediction System** · Software Engineering course project · Phase 2
**Team:** Youssef (`yousseftayea-debug`), Sherif Yasser (`sherif311`), Ahmed (`1AhmedAli1`), Mahmoud (`Mxahmoud`)
**Structure:** based on IEEE 830 / ISO/IEC/IEEE 29148.

---

## 1. Introduction

### 1.1 Purpose
This document specifies the requirements of the Smart Medical Insurance Prediction System, a web application that estimates a person's yearly medical charges from six profile inputs. It is written for the team, the teaching assistants who assess the project, and anyone who maintains it later.

### 1.2 Scope
The system lets a person create an account, enter a sample profile, and receive an estimate of yearly medical charges from a Machine Learning model trained in the team's ML course. Users can save estimates, review and export their history, compare two profiles, see a personal dashboard, and read how accurate the model is.

The system **does not** sell insurance, quote real premiums, give medical advice, or retrain the model. It is an educational project and must be used with sample (non-real) profiles only.

### 1.3 Definitions and abbreviations
| Term | Meaning |
|---|---|
| Estimate | The model's predicted yearly medical charges in US dollars |
| Profile | The six inputs: age, sex, BMI, number of children, smoker, region |
| BMI | Body Mass Index (weight ÷ height²) |
| MAE | Mean Absolute Error: the average size of the model's error |
| RMSE | Root Mean Squared Error: an error measure that weighs large errors more |
| R² | Share of the variation in charges that the model explains |
| CI/CD | Continuous Integration / Continuous Deployment |
| Hash | A one-way transformation used to store passwords safely |

### 1.4 References
- Course Phase 2 requirements (SWE team).
- `Task1_Insurance_Regression_COMPLETED.ipynb`: model training and evaluation.
- `insurance.csv`: public US medical cost dataset (Kaggle), 1,338 rows.
- Diagrams in [`docs/diagrams/`](diagrams/README.md).

### 1.5 Overview
Section 2 describes the product and its users. Section 3 lists the functional requirements. Section 4 lists the non-functional requirements. Section 5 covers data and interfaces. Section 6 traces every requirement to its GitHub issue and its tests.

---

## 2. Overall description

### 2.1 Product perspective
A standalone web application:
- **Frontend:** HTML templates (Jinja) and one CSS file, served by Flask.
- **Backend:** Python 3.11 with Flask; business logic in the `insurance_app` package.
- **Model:** a saved scikit-learn Polynomial Regression (degree 2) pipeline (`best_insurance_model.joblib`), loaded once and never retrained by the app.
- **Storage:** SQLite (`users` and `predictions` tables).
- **Quality:** pytest test suite run by GitHub Actions on every push and pull request.

See the component view in [`diagrams/08_architecture_deployment.md`](diagrams/08_architecture_deployment.md).

### 2.2 Product functions (summary)
1. Account management: register, log in, log out, change password, delete account.
2. Estimate yearly charges, with explanations (what-ifs, similar real people, typical range).
3. Personal history: list, CSV export, delete one, delete all.
4. Compare two profiles and list which inputs changed.
5. Personal dashboard: count, average, minimum, maximum, and two charts.
6. Public "About the model" page with real test metrics and limitations.

### 2.3 Users
| User class | Description | Access |
|---|---|---|
| Guest | Not logged in | Register, log in, About the model |
| Registered user | Logged in | All features, only on their own data |

Users are students and teaching assistants: they can use a web browser but are not expected to know Machine Learning.

### 2.4 Operating environment
- Any modern web browser (desktop or phone).
- Server: Python 3.11, Flask 3, scikit-learn 1.8, pandas, matplotlib, SQLite.
- Local run on Windows, macOS or Linux; online run on a cloud host from the GitHub Student Developer Pack.

### 2.5 Constraints
- C1. The saved model must be used as is; it was trained in the ML course.
- C2. Inputs must stay inside the ranges of the training data (age 18–64, BMI 16–54, children 0–5).
- C3. Every feature is developed on its own branch and merged through a reviewed Pull Request.
- C4. Passwords must never be stored or shown in plain text.

### 2.6 Assumptions and dependencies
- A1. The model file and `insurance.csv` are present in the repository.
- A2. The training data is US data in US dollars; estimates do not describe costs in other countries.
- A3. The hosting service keeps the SQLite file between restarts (persistent disk).

---

## 3. Functional requirements

Priority: **H** = must have, **M** = should have, **L** = nice to have.

### 3.1 Accounts (owner: Sherif)
| ID | Requirement | Priority |
|---|---|---|
| FR-1 | A guest can register with a username (3–30 letters, digits or `_`), a password of at least 8 characters, and a matching repeated password. | H |
| FR-2 | The system rejects a username that is already taken, with a clear message. | H |
| FR-3 | A registered user can log in with username and password; a wrong combination shows "Wrong username or password". | H |
| FR-4 | Every page except Register, Log in and About requires login and sends a guest to the Log in page. | H |
| FR-5 | After log in the user is sent back only to a page of this site, never to an external address. | H |
| FR-6 | A logged-in user can log out. | H |
| FR-7 | A user can change their password after entering the current password. | M |
| FR-8 | A user can delete their account after entering their password; this also deletes all their saved estimates. | M |

### 3.2 Estimate (owner: Youssef; range by Mahmoud)
| ID | Requirement | Priority |
|---|---|---|
| FR-9 | The user enters age, sex, BMI, number of children, smoker and region in an HTML form with sensible defaults. | H |
| FR-10 | The system validates every input (ranges, whole numbers, allowed values) and shows a clear error without saving when a value is invalid. | H |
| FR-11 | For a valid profile the system shows the estimated yearly charges and the profile it used. | H |
| FR-12 | Each estimate is saved with the logged-in user's id. | H |
| FR-13 | For smokers and for BMI above 24.9 the system shows what-ifs: the estimate with that one input changed. | M |
| FR-14 | The system shows how many people in the training data have the same smoker status and an age within ±5 years, and what they paid on average. | M |
| FR-15 | The system shows a typical range: the estimate ± the model's MAE, never below zero, with a link to the About page. | M |

### 3.3 History (owner: Sherif)
| ID | Requirement | Priority |
|---|---|---|
| FR-16 | A user sees only their own saved estimates, newest first. | H |
| FR-17 | A user can download their history as a CSV file; with no history the system says so instead of giving an empty file. | M |
| FR-18 | A user can delete one of their own estimates; trying to delete another user's estimate has no effect. | M |
| FR-19 | A user can delete all their own estimates after confirming. | M |

### 3.4 Compare (owner: Ahmed)
| ID | Requirement | Priority |
|---|---|---|
| FR-20 | A user can enter two profiles (A and B) and see both estimates, the difference in dollars and percent, and which inputs changed. | H |
| FR-21 | Identical profiles are reported as having no input differences; an invalid profile shows a clear error. | M |

### 3.5 Dashboard (owner: Mahmoud)
| ID | Requirement | Priority |
|---|---|---|
| FR-22 | A user sees the number of their saved estimates and their average, lowest and highest estimate, computed over **all** their rows. | H |
| FR-23 | The dashboard shows two charts: average estimate by region and by smoker status. | M |
| FR-24 | With no saved estimates the dashboard says so and links to the Estimate page. | M |

### 3.6 About the model (owner: Ahmed)
| ID | Requirement | Priority |
|---|---|---|
| FR-25 | A public page shows the model type, the data used, the test metrics (R² 0.883, MAE $2,867, RMSE $4,646) and the model's limitations. | M |
| FR-26 | The metrics shown must match the saved model on the original test split; a test checks this. | M |

---

## 4. Non-functional requirements

| ID | Category | Requirement |
|---|---|---|
| NFR-1 | Security | Passwords are stored only as salted hashes (werkzeug); a test checks that the stored value is not the password. |
| NFR-2 | Security | All SQL uses parameter placeholders (`?`), preventing SQL injection; a test checks this. |
| NFR-3 | Security / privacy | A user can never read or delete another user's data (`WHERE user_id = ?`); tests use two users to check this. |
| NFR-4 | Security | Sessions are signed with a secret key taken from the environment (`SECRET_KEY`) in production. |
| NFR-5 | Privacy | Users can delete their data and their account (right to erasure, Egyptian Personal Data Protection Law No. 151 of 2020). The app asks for sample profiles only. |
| NFR-6 | Transparency | Every estimate page states that results are educational estimates, not premiums or medical advice. |
| NFR-7 | Fairness | The About page states that the model uses `sex` only because the dataset contains it, and that real insurers in the US may not price on sex (Affordable Care Act). |
| NFR-8 | Performance | The model is loaded once per process (`lru_cache`); an estimate page responds in under 2 seconds on a normal laptop. |
| NFR-9 | Usability | Forms have labels, sensible defaults, input limits and clear error messages; the layout works on a phone (single column below 760 px). |
| NFR-10 | Accessibility | Keyboard focus is visible, charts have text alternatives, and colours meet contrast for normal text. |
| NFR-11 | Maintainability | Each page is a separate Flask blueprint and each concern a separate module, so team members can work in parallel. |
| NFR-12 | Testability | Every module can use a temporary database (`path` argument or `INSURANCE_DB_PATH`), so tests never touch real data. |
| NFR-13 | Reliability | The automated test suite must pass before a Pull Request is merged (GitHub Actions). |
| NFR-14 | Portability | The app runs on Windows, macOS and Linux with Python 3.11 and the packages in `requirements.txt`. |
| NFR-15 | Deployability | The app runs online on a host from the GitHub Student Developer Pack, deployed by GitHub Actions after the tests pass. |

---

## 5. Data and external interfaces

### 5.1 Data
See [`diagrams/07_er_diagram.md`](diagrams/07_er_diagram.md).
- `users(id, username UNIQUE, password_hash, created_at)`
- `predictions(id, created_at, age, sex, bmi, children, smoker, region, predicted_charges, user_id)`; one user owns many predictions.

### 5.2 User interface
Pages: Create account, Log in, Estimate, History, Compare, Dashboard, About the model, Account. One shared layout (`base.html`) with the navigation, and one stylesheet (`static/style.css`).

### 5.3 Software interfaces
| Component | Use |
|---|---|
| scikit-learn / joblib | Load and run the saved model |
| pandas | Build the model input row; read `insurance.csv` |
| matplotlib | Draw the dashboard charts as PNG images |
| SQLite (`sqlite3`) | Store users and estimates |
| GitHub Actions | Run tests on push and Pull Request; deploy |

### 5.4 Model inputs
`sex` → 1 for male, 0 for female; `smoker` → 1 for yes, 0 for no; `region` → one-hot columns (`region_northwest`, `region_southeast`, `region_southwest`, with northeast as the baseline).

---

## 6. Traceability

| Requirement | Issue / PR | Tests |
|---|---|---|
| FR-1 to FR-6 | #20 / PR #27 | `test_users.py`, `test_web_auth.py` |
| FR-7, FR-8, FR-18, FR-19 | #24 / PR #32 | `test_web_account.py` |
| FR-9 to FR-13 | #19 / PR #18 | `test_predictor.py`, `test_web_predict.py` |
| FR-14 | #23 / PR #30 | `test_similar.py` |
| FR-15 | #26 | `test_analytics.py`, `test_typical_range.py` |
| FR-16, FR-17 | #20 / PR #27 | `test_storage.py`, `test_web_history.py` |
| FR-20, FR-21 | #21 / PR #28 | `test_comparison.py`, `test_web_compare.py` |
| FR-22 to FR-24 | #22, #12 / PR #29 | `test_analytics.py`, `test_web_dashboard.py` |
| FR-25, FR-26 | #25 | `test_model_info.py` |
| NFR-1 | #20 | `test_users.py::test_password_is_stored_as_hash_not_text` |
| NFR-2 | Phase 1 | `test_storage.py::test_sql_values_are_parameterized` |
| NFR-3 | #20, #24 | `test_web_history.py::test_history_shows_only_my_records`, `test_web_account.py::test_cannot_delete_someone_elses_estimate` |
| NFR-13 | #2 | `.github/workflows/python-tests.yml` |

Rows for #25 and #26 refer to the last two features; their tests arrive with those Pull Requests.
