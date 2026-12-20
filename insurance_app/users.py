"""User accounts for the web app: register, log in, look up.

Phase 2 feature owner: شريف ياسر (Sherif Yasser).
Passwords are never stored as text: only a salted hash (werkzeug.security).
"""
import re
import sqlite3

from werkzeug.security import check_password_hash, generate_password_hash

from .storage import init_db

USERNAME_PATTERN = re.compile(r'^[A-Za-z0-9_]{3,30}$')
MIN_PASSWORD_LENGTH = 8


def init_users(path=None):
    """Create the users table, if it does not exist, and return the database file."""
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
    """Return a clean username; raise ValueError with a clear message otherwise."""
    username = (username or '').strip()
    if not USERNAME_PATTERN.match(username):
        raise ValueError('Username must be 3 to 30 letters, numbers or underscores.')
    if len(password or '') < MIN_PASSWORD_LENGTH:
        raise ValueError(f'Password must be at least {MIN_PASSWORD_LENGTH} characters.')
    if password != confirm:
        raise ValueError('The two passwords do not match.')
    return username


def create_user(username, password, path=None):
    """Store a new user with a hashed password and return the new user id."""
    db_file = init_users(path)
    try:
        with sqlite3.connect(db_file) as conn:
            cur = conn.execute(
                'INSERT INTO users (username, password_hash) VALUES (?, ?)',
                (username, generate_password_hash(password)),
            )
            return cur.lastrowid
    except sqlite3.IntegrityError as error:  # UNIQUE(username)
        raise ValueError('That username is already taken.') from error


def verify_user(username, password, path=None):
    """Return the user as a dict if the password is right, otherwise None."""
    db_file = init_users(path)
    with sqlite3.connect(db_file) as conn:
        conn.row_factory = sqlite3.Row
        row = conn.execute('SELECT id, username, password_hash FROM users WHERE username = ?',
                           ((username or '').strip(),)).fetchone()
    if row is None or not check_password_hash(row['password_hash'], password or ''):
        return None
    return {'id': row['id'], 'username': row['username']}


def get_user(user_id, path=None):
    """Return {'id', 'username'} for a user id, or None."""
    db_file = init_users(path)
    with sqlite3.connect(db_file) as conn:
        conn.row_factory = sqlite3.Row
        row = conn.execute('SELECT id, username FROM users WHERE id = ?', (user_id,)).fetchone()
    return dict(row) if row else None
