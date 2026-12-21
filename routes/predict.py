"""Estimate page (Phase 2 owner: Youssef)."""
from flask import Blueprint, current_app, flash, g, render_template, request

from insurance_app.analytics import typical_range
from insurance_app.predictor import explain_estimate, predict, validate_customer
from insurance_app.similar import similar_people
from insurance_app.storage import save_prediction
from routes.auth import login_required
from routes.forms import customer_from_form

bp = Blueprint('predict', __name__)


@bp.route('/', methods=['GET', 'POST'])
@login_required
def index():
    result, values = None, {}
    if request.method == 'POST':
        values = customer_from_form(request.form)
        try:
            customer = validate_customer(**values)
        except ValueError as error:
            flash(str(error))
            return render_template('predict.html', result=None, values=values), 400
        charges = predict(customer)
        save_prediction(customer, charges, current_app.config['DATABASE'], user_id=g.user['id'])
        result = {'charges': charges, 'customer': customer, 'what_ifs': explain_estimate(customer),
                  'similar': similar_people(customer), 'range': typical_range(charges)}
        values = customer
    return render_template('predict.html', result=result, values=values)