"""Side-by-side comparison of two hypothetical prediction scenarios.

Planned feature owner for Phase 1: أحمد علي (Ahmed Ali).
Changes in model predictions do not establish causal or medical effects.
"""
from .predictor import predict, validate_customer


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
    }


def comparison_message(result):
    """Short explanation suitable for the Gradio comparison tab."""
    delta = result['difference']
    if abs(delta) < 0.005:
        return '**The two scenarios have the same predicted yearly charges.**'
    direction = 'higher' if delta > 0 else 'lower'
    percent = result['percent_change']
    detail = '' if percent is None else f' ({abs(percent):.1f}%)'
    return (
        f"**Scenario B is ${abs(delta):,.2f}{detail} {direction} than Scenario A.**  "
        '\n\nThese are model estimates for hypothetical cases, not insurance quotes.'
    )
