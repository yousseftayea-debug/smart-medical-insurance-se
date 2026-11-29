import csv
import sqlite3

import pytest

from insurance_app.storage import (
    CSV_COLUMNS, count_predictions, export_history_csv, get_history, init_db, save_prediction,
)


@pytest.fixture
def demo_db(tmp_path):
    return tmp_path / 'test_predictions.db'


@pytest.fixture
def sample():
    return dict(age=35, sex='male', bmi=28.5, children=1, smoker='no', region='southeast')


def test_database_is_created(demo_db):
    init_db(demo_db)
    assert demo_db.exists()
    assert count_predictions(demo_db) == 0


def test_saved_prediction_appears_in_history(demo_db, sample):
    id_number = save_prediction(sample, 6919.60, demo_db)
    rows = get_history(path=demo_db)
    assert rows[0]['id'] == id_number
    assert rows[0]['age'] == 35
    assert rows[0]['predicted_charges'] == pytest.approx(6919.60)
    assert count_predictions(demo_db) == 1


def test_history_is_ordered_newest_first(demo_db, sample):
    save_prediction(sample, 100, demo_db)
    save_prediction(sample, 200, demo_db)
    assert [r['predicted_charges'] for r in get_history(path=demo_db)] == [200, 100]
    assert len(get_history(limit=1, path=demo_db)) == 1


def test_sql_values_are_parameterized(demo_db, sample):
    sample['region'] = "northwest'); DROP TABLE predictions;--"
    save_prediction(sample, 50, demo_db)
    assert count_predictions(demo_db) == 1
    with sqlite3.connect(demo_db) as conn:
        assert conn.execute('SELECT region FROM predictions').fetchone()[0] == sample['region']


def test_history_limit_out_of_range_fails(demo_db):
    with pytest.raises(ValueError):
        get_history(limit=0, path=demo_db)


def test_empty_history_returns_empty_list(demo_db):
    assert get_history(path=demo_db) == []


def test_multiple_records_keep_their_values(demo_db, sample):
    for age, charges in [(20, 1000.0), (40, 2000.0), (60, 3000.0)]:
        save_prediction(dict(sample, age=age), charges, demo_db)
    rows = get_history(path=demo_db)
    assert [r['age'] for r in rows] == [60, 40, 20]
    assert [r['predicted_charges'] for r in rows] == [3000.0, 2000.0, 1000.0]
    assert count_predictions(demo_db) == 3


def test_export_csv_has_header_and_rows_newest_first(demo_db, sample, tmp_path):
    save_prediction(sample, 100, demo_db)
    save_prediction(dict(sample, smoker='yes'), 200, demo_db)
    out = export_history_csv(tmp_path / 'out.csv', path=demo_db)
    with open(out, newline='', encoding='utf-8') as handle:
        reader = csv.DictReader(handle)
        assert reader.fieldnames == CSV_COLUMNS
        rows = list(reader)
    assert len(rows) == 2
    assert [float(r['predicted_charges']) for r in rows] == [200.0, 100.0]
    assert rows[0]['smoker'] == 'yes'


def test_export_csv_empty_database_fails_clearly(demo_db, tmp_path):
    out = tmp_path / 'empty.csv'
    with pytest.raises(ValueError, match='No saved predictions'):
        export_history_csv(out, path=demo_db)
    assert not out.exists()
