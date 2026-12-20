"""History page and CSV download (Phase 2 owner: Sherif)."""
import tempfile
from pathlib import Path

from flask import Blueprint, current_app, flash, g, redirect, render_template, send_file, url_for

from insurance_app.storage import clear_history, delete_prediction, export_history_csv, get_history
from routes.auth import login_required

bp = Blueprint('history', __name__)


@bp.route('/history')
@login_required
def index():
    records = get_history(path=current_app.config['DATABASE'], user_id=g.user['id'])
    return render_template('history.html', records=records)


@bp.route('/history.csv')
@login_required
def download():
    out = Path(tempfile.mkdtemp()) / 'prediction_history.csv'
    try:
        export_history_csv(out, path=current_app.config['DATABASE'], user_id=g.user['id'])
    except ValueError as error:
        flash(str(error))
        return redirect(url_for('history.index'))
    return send_file(out, as_attachment=True, download_name='prediction_history.csv',
                     mimetype='text/csv')


@bp.route('/history/<int:prediction_id>/delete', methods=['POST'])
@login_required
def delete(prediction_id):
    if delete_prediction(prediction_id, g.user['id'], current_app.config['DATABASE']):
        flash('Estimate deleted.')
    else:
        flash('That estimate was not found in your history.')
    return redirect(url_for('history.index'))


@bp.route('/history/clear', methods=['POST'])
@login_required
def clear():
    removed = clear_history(g.user['id'], current_app.config['DATABASE'])
    flash(f'Deleted {removed} saved estimates.')
    return redirect(url_for('history.index'))