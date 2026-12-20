"""Estimate page (Youssef)."""
from conftest import SAMPLE_FORM

from insurance_app.storage import count_predictions


def test_estimate_page_shows_empty_slip(logged_in):
    response = logged_in.get('/')
    assert response.status_code == 200
    assert b'Fill in the profile' in response.data


def test_estimate_is_shown_and_saved(logged_in, app):
    response = logged_in.post('/', data=SAMPLE_FORM)
    assert response.status_code == 200
    assert b'Estimated yearly charges' in response.data
    assert b'Profile used:' in response.data
    assert count_predictions(app.config['DATABASE']) == 1


def test_smoker_mark_only_for_smokers(logged_in):
    assert b'slip-mark' not in logged_in.post('/', data=SAMPLE_FORM).data
    assert b'slip-mark' in logged_in.post('/', data=dict(SAMPLE_FORM, smoker='yes')).data


def test_invalid_age_is_rejected_and_not_saved(logged_in, app):
    response = logged_in.post('/', data=dict(SAMPLE_FORM, age='12'))
    assert response.status_code == 400
    assert b'Age must be' in response.data
    assert count_predictions(app.config['DATABASE']) == 0


def test_form_has_default_values_on_first_visit(logged_in):
    page = logged_in.get('/').data
    assert b'name="age" min="18" max="64" step="1" required value="35"' in page
    assert b'name="children" min="0" max="5" step="1" required value="1"' in page


def test_what_ifs_shown_for_smoker(logged_in):
    page = logged_in.post('/', data=dict(SAMPLE_FORM, smoker='yes')).data
    assert b'What changes this estimate' in page
    assert b'If this person did not smoke' in page

