"""Dashboard page and the issue #12 fix (Mahmoud)."""
from conftest import SAMPLE_FORM, register_and_login

from insurance_app.analytics import get_summary
from insurance_app.storage import count_predictions, save_prediction


def test_empty_dashboard(logged_in):
    assert b'No saved predictions yet' in logged_in.get('/dashboard').data


def test_dashboard_numbers_and_charts(logged_in):
    logged_in.post('/', data=SAMPLE_FORM)
    logged_in.post('/', data=dict(SAMPLE_FORM, smoker='yes'))
    page = logged_in.get('/dashboard').data
    assert b'Saved predictions: 2' in page
    assert page.count(b'data:image/png;base64,') == 2


def test_dashboard_counts_only_my_predictions(client):
    register_and_login(client, 'sara')
    client.post('/', data=SAMPLE_FORM)
    client.post('/logout')
    register_and_login(client, 'omar')
    assert b'No saved predictions yet' in client.get('/dashboard').data


def test_summary_counts_more_than_1000_rows(tmp_path):
    """Issue #12: the summary used to stop at the latest 1000 rows."""
    db = tmp_path / 'big.db'
    sample = dict(age=35, sex='male', bmi=28.5, children=1, smoker='no', region='southeast')
    for _ in range(1001):
        save_prediction(sample, 100.0, db)
    assert count_predictions(db) == 1001
    assert get_summary(db)['count'] == 1001


def test_dashboard_requires_login(client):
    assert client.get('/dashboard').status_code == 302