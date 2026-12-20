"""Delete records, clear history, change password, delete account (Sherif)."""
from conftest import SAMPLE_FORM, register_and_login

from insurance_app.storage import count_predictions, get_history


def test_delete_one_estimate(logged_in, app):
    logged_in.post('/', data=SAMPLE_FORM)
    logged_in.post('/', data=SAMPLE_FORM)
    first_id = get_history(path=app.config['DATABASE'])[-1]['id']
    response = logged_in.post(f'/history/{first_id}/delete', follow_redirects=True)
    assert b'Estimate deleted' in response.data
    assert count_predictions(app.config['DATABASE']) == 1


def test_cannot_delete_someone_elses_estimate(client, app):
    register_and_login(client, 'sara')
    client.post('/', data=SAMPLE_FORM)
    sara_record = get_history(path=app.config['DATABASE'])[0]['id']
    client.post('/logout')
    register_and_login(client, 'omar')
    response = client.post(f'/history/{sara_record}/delete', follow_redirects=True)
    assert b'not found in your history' in response.data
    assert count_predictions(app.config['DATABASE']) == 1


def test_clear_history(logged_in, app):
    for _ in range(3):
        logged_in.post('/', data=SAMPLE_FORM)
    response = logged_in.post('/history/clear', follow_redirects=True)
    assert b'Deleted 3 saved estimates' in response.data
    assert count_predictions(app.config['DATABASE']) == 0


def test_change_password(logged_in, client):
    response = logged_in.post('/account/password', data={'current': 'secret123', 'new': 'newsecret1', 'confirm': 'newsecret1'}, follow_redirects=True)
    assert b'Password changed' in response.data
    client.post('/logout')
    assert client.post('/login', data={'username': 'sara', 'password': 'secret123'}).status_code == 401
    assert client.post('/login', data={'username': 'sara', 'password': 'newsecret1'}).status_code == 302


def test_change_password_needs_current_password(logged_in):
    response = logged_in.post('/account/password', data={'current': 'wrong-one', 'new': 'newsecret1', 'confirm': 'newsecret1'})
    assert response.status_code == 400
    assert b'current password is not correct' in response.data


def test_delete_account_removes_user_and_data(logged_in, client, app):
    logged_in.post('/', data=SAMPLE_FORM)
    response = logged_in.post('/account/delete', data={'password': 'secret123'}, follow_redirects=True)
    assert b'were deleted' in response.data
    assert count_predictions(app.config['DATABASE']) == 0
    assert client.post('/login', data={'username': 'sara', 'password': 'secret123'}).status_code == 401


def test_account_requires_login(client):
    assert client.get('/account').status_code == 302