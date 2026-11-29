import pytest

from insurance_app.comparison import changed_fields, compare, comparison_message


@pytest.fixture
def person():
    return dict(age=35, sex='male', bmi=28.5, children=1, smoker='no', region='southeast')


def test_same_profile_has_no_difference(person):
    result = compare(person, person)
    assert result['difference'] == pytest.approx(0)
    assert 'same' in comparison_message(result)


def test_comparison_math_is_correct(person):
    other = dict(person, smoker='yes')
    result = compare(person, other)
    assert result['difference'] == pytest.approx(result['charges_b'] - result['charges_a'])
    if result['charges_a']:
        assert result['percent_change'] == pytest.approx(
            100 * result['difference'] / result['charges_a'])


def test_comparison_validates_both_scenarios(person):
    bad = dict(person, age=99)
    with pytest.raises(ValueError):
        compare(person, bad)


def test_identical_profiles_have_no_changed_fields(person):
    assert changed_fields(person, dict(person)) == []
    assert 'No input differences' in comparison_message(compare(person, person))


def test_changed_bmi_and_smoker_are_listed(person):
    other = dict(person, bmi=35.0, smoker='yes')
    assert changed_fields(person, other) == ['bmi', 'smoker']
    message = comparison_message(compare(person, other))
    assert 'Changed inputs: bmi, smoker' in message


def test_bmi_rounding_is_not_a_real_change(person):
    assert changed_fields(person, dict(person, bmi=28.501)) == []


def test_changed_fields_rejects_invalid_scenario_b(person):
    with pytest.raises(ValueError):
        changed_fields(person, dict(person, region='mars'))
