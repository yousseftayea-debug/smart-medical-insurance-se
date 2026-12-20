# Technical documentation (Phase 2)

How the Smart Medical Insurance Prediction System is built, how to run and test it, and where to change things. Requirements are listed in [SRS.md](SRS.md), and the diagrams are in [diagrams/](diagrams/README.md).

## 1. Architecture

Three layers, each in its own folder:

| Layer | Folder | Job |
|---|---|---|
| Presentation | `templates/`, `static/style.css` | HTML pages (Jinja) and one stylesheet |
| Web / routing | `routes/` | One Flask **Blueprint** per page; reads forms, calls the logic, renders a template |
| Logic and data | `insurance_app/` | Validation, model, SQLite, statistics. No Flask code, so it is easy to test |

`app.py` holds the **application factory** `create_app(test_config=None)`. It sets `SECRET_KEY` and `DATABASE`, creates the tables, and registers the blueprints. Tests call `create_app({...})` with a temporary database.

Component diagram: [diagrams/08_architecture_deployment.md](diagrams/08_architecture_deployment.md). Class diagram: [diagrams/04_class_diagram.md](diagrams/04_class_diagram.md).

## 2. Modules

| Module | Main functions | Notes |
|---|---|---|
| `insurance_app/predictor.py` | `validate_customer`, `predict`, `format_customer_summary`, `explain_estimate` | Loads `best_insurance_model.joblib` once (`lru_cache`) and builds the one-hot input row |
| `insurance_app/users.py` | `validate_new_user`, `create_user`, `verify_user`, `get_user`, `change_password`, `delete_user` | werkzeug salted password hashes; `delete_user` also deletes the user's estimates |
| `insurance_app/storage.py` | `init_db`, `save_prediction`, `get_history`, `count_predictions`, `export_history_csv`, `delete_prediction`, `clear_history` | Every query is filtered by `user_id` and uses `?` placeholders |
| `insurance_app/comparison.py` | `compare`, `changed_fields`, `comparison_message` | Difference between two profiles |
| `insurance_app/analytics.py` | `get_summary`, `make_region_chart`, `make_smoker_chart`, `figure_to_base64` | Totals computed in SQL over all of a user's rows; charts are PNGs embedded as base64 |
| `insurance_app/similar.py` | `similar_people` | Same smoker status, age ±5 years, from `insurance.csv` |

## 3. Pages (routes)

| URL | Method | Blueprint | Login |
|---|---|---|---|
| `/register` | GET, POST | `auth` | No |
| `/login` | GET, POST | `auth` | No |
| `/logout` | POST | `auth` | Yes |
| `/` | GET, POST | `predict` | Yes |
| `/history` | GET | `history` | Yes |
| `/history.csv` | GET | `history` | Yes |
| `/history/<id>/delete` | POST | `history` | Yes |
| `/history/clear` | POST | `history` | Yes |
| `/compare` | GET, POST | `compare` | Yes |
| `/dashboard` | GET | `dashboard` | Yes |
| `/account` | GET | `account` | Yes |
| `/account/password` | POST | `account` | Yes |
| `/account/delete` | POST | `account` | Yes |

The `login_required` decorator (`routes/auth.py`) sends guests to `/login?next=...`. The user loaded from the session is available as `g.user`. Actions that change data use POST, never GET.

## 4. Data

SQLite file at `data/predictions.db`; the `INSURANCE_DB_PATH` environment variable overrides it. ER diagram: [diagrams/07_er_diagram.md](diagrams/07_er_diagram.md).

```sql
users(id INTEGER PK, username TEXT UNIQUE, password_hash TEXT, created_at TEXT)
predictions(id INTEGER PK, created_at TEXT, age, sex, bmi, children, smoker, region,
            predicted_charges REAL, user_id INTEGER)
```

## 5. Model

| Item | Value |
|---|---|
| Type | Polynomial Regression, degree 2 (scikit-learn pipeline) |
| File | `best_insurance_model.joblib` (trained in `Task1_Insurance_Regression_COMPLETED.ipynb`) |
| Data | `insurance.csv`: 1,338 rows, 1 duplicate removed → 1,337 |
| Split | 80/20, `random_state=42` → 1,069 train / 268 test |
| Test R² | 0.883 |
| Test MAE | $2,867.32 |
| Test RMSE | $4,646.06 |
| Cross-validation R² | 0.820 |

The app only loads the model and never retrains it.

## 6. Configuration

| Variable | Default | Use |
|---|---|---|
| `SECRET_KEY` | `dev-only-change-me` | Signs the session cookie. **Must** be set to a long random value online |
| `INSURANCE_DB_PATH` | `data/predictions.db` | Where the SQLite file lives (use a persistent disk online) |
| `HOST`, `PORT` | `127.0.0.1`, `5000` | Address for `python app.py` |
| `FLASK_DEBUG` | off | `1` turns on debug mode locally only |

## 7. Run locally

```bash
python -m venv .venv
.venv\Scripts\activate        # Windows
source .venv/bin/activate     # macOS / Linux
pip install -r requirements-dev.txt
python app.py
```
Open http://127.0.0.1:5000, create an account, and log in.

## 8. Tests

```bash
python -m pytest -q
```
Each test file covers one module or one page:

| File | Covers |
|---|---|
| `test_predictor.py` | Validation ranges, model output, what-if explanations |
| `test_users.py` | Register rules, hashing, log in |
| `test_storage.py` | Save, order, limit, CSV export, delete, SQL placeholders |
| `test_comparison.py` | Differences, changed fields, edge cases |
| `test_analytics.py` | Summary numbers, grouping by smoker, charts for empty and filled data |
| `test_similar.py` | Similar-people statistics |
| `test_web_*.py` | Each page through the Flask test client, including login protection, one user not seeing another's data, and the dashboard counting more than 1000 rows |

Tests always use a temporary database (`tmp_path` fixture), never the real one.

## 9. CI/CD

- **CI:** `.github/workflows/python-tests.yml` runs `pytest` on Python 3.11 on every push to `main`, `feature/**` and `fix/**`, and on every Pull Request to `main`.
- **CD (planned):** after the tests pass on `main`, a deploy job publishes the app to the host chosen from the GitHub Student Developer Pack. It runs with `gunicorn "app:create_app()"`, with `SECRET_KEY` and `INSURANCE_DB_PATH` set in the host's settings. Diagram: [diagrams/08_architecture_deployment.md](diagrams/08_architecture_deployment.md).

## 10. Git workflow

1. Open or pick an issue on the board.
2. `git switch -c feature/<name>` from the latest `main`.
3. Make small commits with clear messages (`feat(...)`, `fix(...)`, `test(...)`, `docs(...)`).
4. Push the branch and open a Pull Request that says `Closes #<issue>`.
5. GitHub Actions must pass and a teammate must approve; then merge into `main`.
