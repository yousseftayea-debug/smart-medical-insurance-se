"""About the model page, open to everyone (Phase 2 owner: Ahmed)."""
from flask import Blueprint, render_template

from insurance_app import model_info

bp = Blueprint('about', __name__)


@bp.route('/about')
def index():
    return render_template('about.html', info=model_info)