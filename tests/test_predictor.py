import pytest

from insurance_app.predictor import format_customer_summary, load_model, predict, validate_customer


@pytest.fixture
def example():
    return dict(age=35, sex='male', bmi=28.5, children=1, smoker='no', region='southeast')


def test_saved_model_is_available():
    model, columns = load_model()
    assert hasattr(model, 'predict')
    assert 'age' in columns and 'region_southeast' in columns


def test_prediction_returns_a_nonnegative_number(example):
    assert isinstance(predict(example), float)
    assert predict(example) >= 0


def test_predict_is_repeatable(example):
    assert predict(example) == pytest.approx(predict(example))


def test_valid_customer_has_the_expected_fields(example):
    assert validate_customer(**example)['age'] == 35


@pytest.mark.parametrize('field,value', [
    ('age', 12), ('age', 35.5), ('bmi', 2), ('bmi', float('nan')),
    ('children', -1), ('children', 1.5), ('smoker', 'sometimes'),
    ('sex', 'unknown'), ('region', 'unknown'),
])
def test_invalid_inputs_are_rejected(example, field, value):
    example[field] = value
    with pytest.raises(ValueError):
        validate_customer(**example)


def test_format_customer_summary_shows_validated_values(example):
    text = format_customer_summary(example)
    assert 'age 35' in text
    assert 'BMI 28.5' in text
    assert 'region: southeast' in text
    assert 'smoker: no' in text


def test_format_customer_summary_rejects_invalid_age(example):
    example['age'] = -1
    with pytest.raises(ValueError, match='Age'):
        format_customer_summary(example)
