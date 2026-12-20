"""User accounts: validation, hashing and login checks (Sherif)."""
import sqlite3

import pytest

from insurance_app.users import create_user, get_user, validate_new_user, verify_user


def test_password_is_stored_as_hash_not_text(tmp_path):
    db = tmp_path / 'u.db'
    create_user('sara', 'secret123', db)
    with sqlite3.connect(db) as conn:
        stored = conn.execute('SELECT password_hash FROM users').fetchone()[0]
    assert stored != 'secret123'
    assert 'secret123' not in stored


def test_verify_user_right_and_wrong_password(tmp_path):
    db = tmp_path / 'u.db'
    user_id = create_user('sara', 'secret123', db)
    assert verify_user('sara', 'secret123', db) == {'id': user_id, 'username': 'sara'}
    assert verify_user('sara', 'wrong-pass', db) is None
    assert verify_user('nobody', 'secret123', db) is None


def test_duplicate_username_is_rejected(tmp_path):
    db = tmp_path / 'u.db'
    create_user('sara', 'secret123', db)
    with pytest.raises(ValueError, match='already taken'):
        create_user('sara', 'another123', db)


@pytest.mark.parametrize('username,password,confirm,message', [
    ('ab', 'secret123', 'secret123', 'Username'),
    ('bad name', 'secret123', 'secret123', 'Username'),
    ('sara', 'short', 'short', 'at least 8'),
    ('sara', 'secret123', 'secret124', 'do not match'),
])
def test_new_user_validation(username, password, confirm, message):
    with pytest.raises(ValueError, match=message):
        validate_new_user(username, password, confirm)


def test_get_user_returns_none_for_unknown_id(tmp_path):
    assert get_user(999, tmp_path / 'u.db') is None
