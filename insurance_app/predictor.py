"""Input checks and model predictions for the insurance demo.

Planned feature owner for Phase 1: يوسف طايع (Youssef Tayeaa).
The model was trained separately in the original Machine Learning assignment.
"""
from functools import lru_cache
from math import isfinite
from pathlib import Path

import joblib
import pandas as pd

MODEL_FILE = Path(__file__).resolve().parent.parent / 'best_insurance_model.joblib'
REGIONS = ('northeast', 'northwest', 'southeast', 'southwest')


@lru_cache(maxsize=1)
def load_model():
    """Load the already-trained model and expected column names once."""
    bundle = joblib.load(MODEL_FILE)
    if not isinstance(bundle, dict) or not {'model', 'features'} <= bundle.keys():
        raise ValueError('The saved model file is missing required information.')
    return bundle['model'], bundle['features']


def validate_customer(age, sex, bmi, children, smoker, region):
    """Return clean input values; raise ValueError for invalid inputs."""
    try:
        age_number = float(age)
        bmi_number = float(bmi)
        child_number = float(children)
    except (TypeError, ValueError) as exc:
        raise ValueError('Age, BMI and children must be numbers.') from exc

    if not all(isfinite(number) for number in (age_number, bmi_number, child_number)):
        raise ValueError('Numbers must be finite.')
    if not (age_number.is_integer() and 18 <= age_number <= 64):
        raise ValueError('Age must be a whole number between 18 and 64.')
    if not 16 <= bmi_number <= 54:
        raise ValueError('BMI must be between 16 and 54.')
    if not (child_number.is_integer() and 0 <= child_number <= 5):
        raise ValueError('Children must be a whole number between 0 and 5.')
    if sex not in ('female', 'male'):
        raise ValueError('Choose a valid sex.')
    if smoker not in ('yes', 'no'):
        raise ValueError('Choose a valid smoking status.')
    if region not in REGIONS:
        raise ValueError('Choose a valid region.')
    return {
        'age': int(age_number), 'sex': sex, 'bmi': round(bmi_number, 2),
        'children': int(child_number), 'smoker': smoker, 'region': region,
    }


def format_customer_summary(customer):
    """Return a short Markdown summary of a validated customer profile."""
    valid = validate_customer(**customer)
    return (
        f"**Profile used:** age {valid['age']}, {valid['sex']}, "
        f"BMI {valid['bmi']:.1f}, {valid['children']} children, "
        f"smoker: {valid['smoker']}, region: {valid['region']}"
    )


def predict(customer):
    """Predict yearly medical charges in dollars using the saved model."""
    valid = validate_customer(**customer)
    model, columns = load_model()
    row = {column: 0 for column in columns}
    row.update({
        'age': valid['age'],
        'sex': 1 if valid['sex'] == 'male' else 0,
        'bmi': valid['bmi'],
        'children': valid['children'],
        'smoker': 1 if valid['smoker'] == 'yes' else 0,
    })
    region_column = 'region_' + valid['region']
    if region_column in row:
        row[region_column] = 1
    X = pd.DataFrame([row], columns=columns)
    result = float(model.predict(X)[0])
    if not isfinite(result):
        raise ValueError('The model returned an invalid prediction.')
    # Medical charges cannot be below zero. This is a demo UI safeguard.
    return max(0.0, result)


HEALTHY_BMI_LIMIT = 24.9  # upper end of the WHO "normal weight" BMI range


def explain_estimate(customer):
    """Phase 2 (Youssef): simple what-ifs that show what moves this estimate.

    Each item re-runs the same model with ONE input changed. The model has
    interactions (degree 2), so the items are not meant to add up, and they
    are model behaviour, not medical advice.
    """
    valid = validate_customer(**customer)
    base = predict(valid)
    what_ifs = []
    if valid['smoker'] == 'yes':
        what_ifs.append(('If this person did not smoke', dict(valid, smoker='no')))
    if valid['bmi'] > HEALTHY_BMI_LIMIT:
        what_ifs.append((f'If BMI were {HEALTHY_BMI_LIMIT}', dict(valid, bmi=HEALTHY_BMI_LIMIT)))
    items = []
    for label, changed in what_ifs:
        estimate = predict(changed)
        items.append({'label': label, 'estimate': estimate, 'difference': estimate - base})
    return items
