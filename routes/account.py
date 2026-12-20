"""Account page: change password, delete account (Phase 2 owner: Sherif)."""
from flask import (Blueprint, current_app, flash, g, redirect, render_template,
                   request, session, url_for)

from insurance_app.users import change_password, delete_user
from routes.auth import login_required

bp = Blueprint('account', __name__)


@bp.route('/account')
@login_required
def index():
    return render_template('account.html')


@bp.route('/account/password', methods=['POST'])
@login_required
def password():
    try:
        change_password(g.user['id'], request.form.get('current'), request.form.get('new'),
                        request.form.get('confirm'), current_app.config['DATABASE'])
    except ValueError as error:
        flash(str(error))
        return render_template('account.html'), 400
    flash('Password changed.')
    return redirect(url_for('account.index'))


@bp.route('/account/delete', methods=['POST'])
@login_required
def delete():
    try:
        delete_user(g.user['id'], request.form.get('password'), current_app.config['DATABASE'])
    except ValueError as error:
        flash(str(error))
        return render_template('account.html'), 400
    session.clear()
    flash('Your account and all of its saved estimates were deleted.')
    return redirect(url_for('auth.register'))