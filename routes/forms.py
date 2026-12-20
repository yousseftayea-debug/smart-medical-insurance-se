"""Shared helper: read the 6 customer fields from an HTML form (Youssef)."""

FIELDS = ('age', 'sex', 'bmi', 'children', 'smoker', 'region')


def customer_from_form(form, prefix=''):
    """Return the raw customer dict for fields named e.g. 'age' or 'a_age'."""
    return {field: form.get(prefix + field, '') for field in FIELDS}
