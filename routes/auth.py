"""Register, log in and log out pages (Phase 2 owner: Sherif)."""
import functools

from flask import (Blueprint, current_app, flash, g, redirect, render_template,
                   request, session, url_for)

from insurance_app.users import create_user, get_user, validate_new_user, verify_user

bp = Blueprint('auth', __name__)


@bp.before_app_request
def load_logged_in_user():
    """Put the logged-in user (or None) in g.user for every request."""
    user_id = session.get('user_id')
    g.user = get_user(user_id, current_app.config['DATABASE']) if user_id else None


def login_required(view):
    """Decorator: send visitors who are not logged in to the login page."""
    @functools.wraps(view)
    def wrapped(**kwargs):
        if g.user is None:
            flash('Please log in first.')
            return redirect(url_for('auth.login', next=request.path))
        return view(**kwargs)
    return wrapped


@bp.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        try:
            username = validate_new_user(request.form.get('username'),
                                         request.form.get('password'),
                                         request.form.get('confirm'))
            create_user(username, request.form['password'], current_app.config['DATABASE'])
        except ValueError as error:
            flash(str(error))
            return render_template('auth/register.html', username=request.form.get('username', '')), 400
        flash('Account created. You can log in now.')
        return redirect(url_for('auth.login'))
    return render_template('auth/register.html', username='')


@bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        user = verify_user(request.form.get('username'), request.form.get('password'),
                           current_app.config['DATABASE'])
        if user is None:
            flash('Wrong username or password.')
            return render_template('auth/login.html', username=request.form.get('username', '')), 401
        session.clear()
        session['user_id'] = user['id']
        next_page = request.args.get('next', '')
        # only allow local paths, never another website
        return redirect(next_page if next_page.startswith('/') and not next_page.startswith('//')
                        else url_for('predict.index'))
    return render_template('auth/login.html', username='')


@bp.route('/logout', methods=['POST'])
def logout():
    session.clear()
    flash('You are logged out.')
    return redirect(url_for('auth.login'))
