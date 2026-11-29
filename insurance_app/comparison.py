"""Side-by-side comparison of two hypothetical prediction scenarios.

Planned feature owner for Phase 1: أحمد علي (Ahmed Ali).
Changes in model predictions do not establish causal or medical effects.
"""
from .predictor import predict, validate_customer


FIELDS = ('age', 'sex', 'bmi', 'children', 'smoker', 'region')


def changed_fields(first, second):
    """Return the names of input fields whose validated values differ."""
    valid_a = validate_customer(**first)
    valid_b = validate_customer(**second)
    return [field for field in FIELDS if valid_a[field] != valid_b[field]]


def compare(first, second):
    """Return predicted charges for two inputs and their difference."""
    scenario_a = validate_customer(**first)
    scenario_b = validate_customer(**second)
    charge_a = predict(scenario_a)
    charge_b = predict(scenario_b)
    difference = charge_b - charge_a
    percentage = (difference / charge_a * 100) if charge_a > 0 else None
    return {
        'scenario_a': scenario_a, 'scenario_b': scenario_b,
        'charges_a': charge_a, 'charges_b': charge_b,
        'difference': difference, 'percent_change': percentage,
        'changed_fields': changed_fields(scenario_a, scenario_b),
    }


def changes_text(fields):
    """Readable line listing which inputs changed from A to B."""
    if not fields:
        return 'No input differences.'
    return 'Changed inputs: ' + ', '.join(fields) + '.'


def comparison_message(result):
    """Short explanation suitable for the Gradio comparison tab."""
    delta = result['difference']
    changes = changes_text(result.get('changed_fields', []))
    if abs(delta) < 0.005:
        return f'**The two scenarios have the same predicted yearly charges.**\n\n{changes}'
    direction = 'higher' if delta > 0 else 'lower'
    percent = result['percent_change']
    detail = '' if percent is None else f' ({abs(percent):.1f}%)'
    return (
        f"**Scenario B is ${abs(delta):,.2f}{detail} {direction} than Scenario A.**  "
        f'\n\n{changes}'
        '\n\nThese are model estimates for hypothetical cases, not insurance quotes.'
    )
