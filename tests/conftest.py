"""Shared test fixtures for the Flask app (Youssef)."""
import pytest

from app import create_app


@pytest.fixture
def app(tmp_path):
    return create_app({'TESTING': True, 'SECRET_KEY': 'test', 'DATABASE': str(tmp_path / 'test.db')})


@pytest.fixture
def client(app):
    return app.test_client()


def register_and_login(client, username='sara', password='secret123'):
    client.post('/register', data={'username': username, 'password': password, 'confirm': password})
    return client.post('/login', data={'username': username, 'password': password})


@pytest.fixture
def logged_in(client):
    register_and_login(client)
    return client


SAMPLE_FORM = {'age': '35', 'sex': 'male', 'bmi': '28.5', 'children': '1', 'smoker': 'no', 'region': 'southeast'}
