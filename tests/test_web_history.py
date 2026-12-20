"""History page and CSV download, per user (Sherif)."""
from conftest import SAMPLE_FORM, register_and_login


def test_empty_history_message(logged_in):
    assert b'No saved estimates yet' in logged_in.get('/history').data


def test_history_shows_only_my_records(client):
    register_and_login(client, 'sara')
    client.post('/', data=dict(SAMPLE_FORM, age='40'))
    client.post('/logout')
    register_and_login(client, 'omar')
    client.post('/', data=dict(SAMPLE_FORM, age='22'))
    page = client.get('/history').data
    assert b'<td>22</td>' in page
    assert b'<td>40</td>' not in page


def test_csv_download(logged_in):
    logged_in.post('/', data=SAMPLE_FORM)
    response = logged_in.get('/history.csv')
    assert response.status_code == 200
    assert response.mimetype == 'text/csv'
    assert response.data.startswith(b'id,created_at')


def test_csv_download_with_no_records_redirects(logged_in):
    response = logged_in.get('/history.csv', follow_redirects=True)
    assert b'No saved predictions to export yet' in response.data
