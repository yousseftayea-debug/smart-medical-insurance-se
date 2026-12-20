"""User accounts for the web app (Phase 2 owner: Sherif)."""
import re
import sqlite3

from werkzeug.security import check_password_hash, generate_password_hash

from .storage import init_db

USERNAME_PATTERN = re.compile(r'^[A-Za-z0-9_]{3,30}$')
MIN_PASSWORD_LENGTH = 8


def init_users(path=None):
    db_file = init_db(path)
    with sqlite3.connect(db_file) as conn:
        conn.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL UNIQUE,
                password_hash TEXT NOT NULL,
                created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%d %H:%M:%S','now'))
            )
        ''')
    return db_file


def validate_new_user(username, password, confirm):
    username = (username or '').strip()
    if not USERNAME_PATTERN.match(username):
        raise ValueError('Username must be 3 to 30 letters, numbers or underscores.')
    if len(password or '') < MIN_PASSWORD_LENGTH:
        raise ValueError(f'Password must be at least {MIN_PASSWORD_LENGTH} characters.')
    if password != confirm:
        raise ValueError('The two passwords do not match.')
    return username


def create_user(username, password, path=None):
    db_file = init_users(path)
    try:
        with sqlite3.connect(db_file) as conn:
            cur = conn.execute(
                'INSERT INTO users (username, password_hash) VALUES (?, ?)',
                (username, generate_password_hash(password)),
            )
            return cur.lastrowid
    except sqlite3.IntegrityError as error:
        raise ValueError('That username is already taken.') from error


def verify_user(username, password, path=None):
    db_file = init_users(path)
    with sqlite3.connect(db_file) as conn:
        conn.row_factory = sqlite3.Row
        row = conn.execute('SELECT id, username, password_hash FROM users WHERE username = ?',
                           ((username or '').strip(),)).fetchone()
    if row is None or not check_password_hash(row['password_hash'], password or ''):
        return None
    return {'id': row['id'], 'username': row['username']}


def get_user(user_id, path=None):
    db_file = init_users(path)
    with sqlite3.connect(db_file) as conn:
        conn.row_factory = sqlite3.Row
        row = conn.execute('SELECT id, username FROM users WHERE id = ?', (user_id,)).fetchone()
    return dict(row) if row else None


def change_password(user_id, current, new, confirm, path=None):
    db_file = init_users(path)
    with sqlite3.connect(db_file) as conn:
        row = conn.execute('SELECT password_hash FROM users WHERE id = ?', (user_id,)).fetchone()
        if row is None or not check_password_hash(row[0], current or ''):
            raise ValueError('Your current password is not correct.')
        if len(new or '') < MIN_PASSWORD_LENGTH:
            raise ValueError(f'Password must be at least {MIN_PASSWORD_LENGTH} characters.')
        if new != confirm:
            raise ValueError('The two passwords do not match.')
        conn.execute('UPDATE users SET password_hash = ? WHERE id = ?',
                     (generate_password_hash(new), user_id))


def delete_user(user_id, password, path=None):
    db_file = init_users(path)
    with sqlite3.connect(db_file) as conn:
        row = conn.execute('SELECT password_hash FROM users WHERE id = ?', (user_id,)).fetchone()
        if row is None or not check_password_hash(row[0], password or ''):
            raise ValueError('Your password is not correct.')
        conn.execute('DELETE FROM predictions WHERE user_id = ?', (user_id,))
        conn.execute('DELETE FROM users WHERE id = ?', (user_id,))