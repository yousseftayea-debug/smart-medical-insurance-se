"""Compare page (Ahmed)."""
from conftest import SAMPLE_FORM


def both(a, b):
    data = {f'a_{k}': v for k, v in a.items()}
    data.update({f'b_{k}': v for k, v in b.items()})
    return data


def test_compare_shows_difference_and_changed_fields(logged_in):
    response = logged_in.post('/compare', data=both(SAMPLE_FORM, dict(SAMPLE_FORM, smoker='yes')))
    assert response.status_code == 200
    assert b'Scenario B is $' in response.data
    assert b'Changed inputs: smoker.' in response.data


def test_identical_profiles(logged_in):
    response = logged_in.post('/compare', data=both(SAMPLE_FORM, SAMPLE_FORM))
    assert b'same estimate' in response.data
    assert b'No input differences.' in response.data


def test_invalid_scenario_b(logged_in):
    response = logged_in.post('/compare', data=both(SAMPLE_FORM, dict(SAMPLE_FORM, region='mars')))
    assert response.status_code == 400
    assert b'Choose a valid region' in response.data


def test_compare_requires_login(client):
    assert client.get('/compare').status_code == 302