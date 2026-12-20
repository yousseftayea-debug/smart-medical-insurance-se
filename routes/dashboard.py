"""Dashboard page with summary numbers and two charts (Phase 2 owner: Mahmoud)."""
from flask import Blueprint, current_app, g, render_template

from insurance_app.analytics import figure_to_base64, get_summary, make_region_chart, make_smoker_chart
from routes.auth import login_required

bp = Blueprint('dashboard', __name__)


@bp.route('/dashboard')
@login_required
def index():
    summary = get_summary(current_app.config['DATABASE'], user_id=g.user['id'])
    charts = None
    if summary['count']:
        charts = {
            'region': figure_to_base64(make_region_chart(summary)),
            'smoker': figure_to_base64(make_smoker_chart(summary)),
        }
    return render_template('dashboard.html', summary=summary, charts=charts)