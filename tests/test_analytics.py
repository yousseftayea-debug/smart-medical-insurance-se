import matplotlib.pyplot as plt
import pytest

from insurance_app.analytics import get_summary, make_region_chart, make_smoker_chart
from insurance_app.storage import save_prediction


@pytest.fixture
def sample():
    return dict(age=35, sex='male', bmi=28.5, children=1, smoker='no', region='southeast')


def test_empty_database_has_zero_count(tmp_path):
    result = get_summary(tmp_path / 'empty.db')
    assert result['count'] == 0
    assert result['by_region'] == {}
    assert result['by_smoker'] == {}


def test_summary_calculations(tmp_path, sample):
    db = tmp_path / 'sample.db'
    save_prediction(sample, 100, db)
    save_prediction(dict(sample, region='northwest', smoker='yes'), 300, db)
    result = get_summary(db)
    assert result['count'] == 2
    assert result['average'] == pytest.approx(200)
    assert result['minimum'] == 100
    assert result['maximum'] == 300
    assert result['smokers'] == 1
    assert result['by_region'] == {'northwest': 300, 'southeast': 100}


def test_chart_is_created_for_empty_and_filled_data(tmp_path, sample):
    db = tmp_path / 'chart.db'
    figure = make_region_chart(get_summary(db))
    assert len(figure.axes) == 1
    plt.close(figure)
    save_prediction(sample, 200, db)
    figure2 = make_region_chart(get_summary(db))
    assert len(figure2.axes[0].patches) == 1
    plt.close(figure2)


def test_summary_groups_by_smoker(tmp_path, sample):
    db = tmp_path / 'smoker.db'
    save_prediction(sample, 100, db)
    save_prediction(sample, 200, db)
    save_prediction(dict(sample, smoker='yes'), 900, db)
    assert get_summary(db)['by_smoker'] == {'no': 150, 'yes': 900}


def test_smoker_chart_for_empty_and_filled_data(tmp_path, sample):
    db = tmp_path / 'smoker_chart.db'
    empty = make_smoker_chart(get_summary(db))
    assert len(empty.axes[0].patches) == 0
    plt.close(empty)
    save_prediction(sample, 100, db)
    save_prediction(dict(sample, smoker='yes'), 900, db)
    filled = make_smoker_chart(get_summary(db))
    assert len(filled.axes[0].patches) == 2
    plt.close(filled)



def test_typical_range_uses_model_error():
    from insurance_app.analytics import typical_range
    from insurance_app.model_info import TEST_MAE

    result = typical_range(10000)
    assert result['low'] == pytest.approx(10000 - TEST_MAE)
    assert result['high'] == pytest.approx(10000 + TEST_MAE)


def test_typical_range_never_below_zero():
    from insurance_app.analytics import typical_range

    assert typical_range(1000, error=2867)['low'] == 0.0