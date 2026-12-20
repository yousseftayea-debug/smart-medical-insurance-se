"""Compare two scenarios page (Phase 2 owner: Ahmed)."""
from flask import Blueprint, flash, render_template, request

from insurance_app.comparison import compare, changes_text
from routes.auth import login_required
from routes.forms import customer_from_form

bp = Blueprint('compare', __name__)

DEFAULT_A = {'age': 35, 'sex': 'male', 'bmi': 25.0, 'children': 1, 'smoker': 'no', 'region': 'southeast'}
DEFAULT_B = dict(DEFAULT_A, bmi=32.0)


@bp.route('/compare', methods=['GET', 'POST'])
@login_required
def index():
    a, b, result = DEFAULT_A, DEFAULT_B, None
    if request.method == 'POST':
        a, b = customer_from_form(request.form, 'a_'), customer_from_form(request.form, 'b_')
        try:
            result = compare(a, b)
        except ValueError as error:
            flash(str(error))
            return render_template('compare.html', a=a, b=b, result=None), 400
        result['changes'] = changes_text(result['changed_fields'])
        a, b = result['scenario_a'], result['scenario_b']
    return render_template('compare.html', a=a, b=b, result=result)