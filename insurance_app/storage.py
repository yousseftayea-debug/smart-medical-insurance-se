"""Local SQLite storage for demo predictions.

Planned feature owner for Phase 1: شريف ياسر (Sherif Yasser).
The app stores demonstration inputs only; do not enter real customer data.
"""
import csv
import os
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_DB = ROOT / 'data' / 'predictions.db'
DEFAULT_EXPORT_DIR = ROOT / 'data' / 'exports'
CSV_COLUMNS = [
    'id', 'created_at', 'age', 'sex', 'bmi', 'children',
    'smoker', 'region', 'predicted_charges',
]


def database_path():
    """Allow tests and demos to select a separate SQLite file."""
    return Path(os.environ.get('INSURANCE_DB_PATH', str(DEFAULT_DB)))


def init_db(path=None):
    """Create the predictions table, if it does not exist."""
    db_file = Path(path) if path is not None else database_path()
    db_file.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(db_file) as conn:
        conn.execute('''
            CREATE TABLE IF NOT EXISTS predictions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%d %H:%M:%S','now')),
                age INTEGER NOT NULL,
                sex TEXT NOT NULL,
                bmi REAL NOT NULL,
                children INTEGER NOT NULL,
                smoker TEXT NOT NULL,
                region TEXT NOT NULL,
                predicted_charges REAL NOT NULL,
                user_id INTEGER
            )
        ''')
        columns = [row[1] for row in conn.execute('PRAGMA table_info(predictions)')]
        if 'user_id' not in columns:  # databases created before Phase 2
            conn.execute('ALTER TABLE predictions ADD COLUMN user_id INTEGER')
    return db_file


def save_prediction(customer, charges, path=None, user_id=None):
    """Save one prediction. SQL placeholders keep input separate from SQL."""
    db_file = init_db(path)
    with sqlite3.connect(db_file) as conn:
        cur = conn.execute('''
            INSERT INTO predictions
              (age, sex, bmi, children, smoker, region, predicted_charges, user_id)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            customer['age'], customer['sex'], customer['bmi'],
            customer['children'], customer['smoker'], customer['region'],
            float(charges), user_id,
        ))
        return cur.lastrowid


def get_history(limit=200, path=None, user_id=None):
    """Return the newest predictions first, as a list of dictionaries."""
    db_file = init_db(path)
    count = int(limit)
    if not 1 <= count <= 1000:
        raise ValueError('History limit must be between 1 and 1000.')
    with sqlite3.connect(db_file) as conn:
        conn.row_factory = sqlite3.Row
        if user_id is None:
            results = conn.execute('''
                SELECT id, created_at, age, sex, bmi, children, smoker,
                       region, predicted_charges
                FROM predictions ORDER BY id DESC LIMIT ?
            ''', (count,)).fetchall()
        else:
            results = conn.execute('''
                SELECT id, created_at, age, sex, bmi, children, smoker,
                       region, predicted_charges
                FROM predictions WHERE user_id = ? ORDER BY id DESC LIMIT ?
            ''', (user_id, count)).fetchall()
    return [dict(row) for row in results]


def count_predictions(path=None, user_id=None):
    db_file = init_db(path)
    with sqlite3.connect(db_file) as conn:
        if user_id is None:
            return conn.execute('SELECT COUNT(*) FROM predictions').fetchone()[0]
        return conn.execute('SELECT COUNT(*) FROM predictions WHERE user_id = ?',
                            (user_id,)).fetchone()[0]


def export_history_csv(output_path=None, limit=1000, path=None, user_id=None):
    """Write recent predictions (newest first) to a CSV file and return its path.

    Raises ValueError when there is nothing to export, so the UI can show
    a clear message instead of an empty download.
    """
    records = get_history(limit=limit, path=path, user_id=user_id)
    if not records:
        raise ValueError('No saved predictions to export yet. Make a prediction first.')
    out_file = Path(output_path) if output_path is not None else (
        DEFAULT_EXPORT_DIR / 'prediction_history.csv')
    out_file.parent.mkdir(parents=True, exist_ok=True)
    with open(out_file, 'w', newline='', encoding='utf-8') as handle:
        writer = csv.DictWriter(handle, fieldnames=CSV_COLUMNS)
        writer.writeheader()
        writer.writerows(records)
    return out_file
def delete_prediction(prediction_id, user_id, path=None):
    """Delete one saved prediction belonging to this user."""
    db_file = init_db(path)
    with sqlite3.connect(db_file) as conn:
        cur = conn.execute('DELETE FROM predictions WHERE id = ? AND user_id = ?',
                           (prediction_id, user_id))
        return cur.rowcount == 1


def clear_history(user_id, path=None):
    """Delete all saved predictions of one user."""
    db_file = init_db(path)
    with sqlite3.connect(db_file) as conn:
        return conn.execute('DELETE FROM predictions WHERE user_id = ?', (user_id,)).rowcount