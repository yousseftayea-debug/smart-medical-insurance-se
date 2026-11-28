import pytest

from insurance_app.comparison import compare, comparison_message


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
