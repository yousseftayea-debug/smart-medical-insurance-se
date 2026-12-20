"""Register / log in / log out pages (Sherif)."""
from conftest import register_and_login


def test_pages_require_login(client):
    for page in ['/', '/history']:
        response = client.get(page)
        assert response.status_code == 302
        assert '/login' in response.headers['Location']


def test_register_then_login_then_logout(client):
    response = client.post('/register', data={'username': 'sara', 'password': 'secret123', 'confirm': 'secret123'})
    assert response.status_code == 302
    response = client.post('/login', data={'username': 'sara', 'password': 'secret123'}, follow_redirects=True)
    assert b'Estimate yearly medical charges' in response.data
    assert b'sara' in response.data
    response = client.post('/logout', follow_redirects=True)
    assert b'You are logged out' in response.data
    assert client.get('/').status_code == 302


def test_wrong_password_shows_message(client):
    register_and_login(client)
    client.post('/logout')
    response = client.post('/login', data={'username': 'sara', 'password': 'nope-nope'})
    assert response.status_code == 401
    assert b'Wrong username or password' in response.data


def test_register_errors_are_shown(client):
    response = client.post('/register', data={'username': 'sara', 'password': 'secret123', 'confirm': 'different1'})
    assert response.status_code == 400
    assert b'do not match' in response.data


def test_login_redirect_only_to_local_pages(client):
    client.post('/register', data={'username': 'sara', 'password': 'secret123', 'confirm': 'secret123'})
    response = client.post('/login?next=https://evil.example', data={'username': 'sara', 'password': 'secret123'})
    assert response.headers['Location'] == '/'
