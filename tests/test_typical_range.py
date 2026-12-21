"""Typical range shown under each estimate (Mahmoud)."""
from conftest import SAMPLE_FORM


def test_typical_range_is_shown(logged_in):
    page = logged_in.post('/', data=SAMPLE_FORM).data
    assert b'Usually between $' in page
    assert b'how we know' in page