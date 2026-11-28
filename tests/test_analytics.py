import matplotlib.pyplot as plt
import pytest

from insurance_app.analytics import get_summary, make_region_chart
from insurance_app.storage import save_prediction


@pytest.fixture
def sample():
    return dict(age=35, sex='male', bmi=28.5, children=1, smoker='no', region='southeast')


def test_empty_database_has_zero_count(tmp_path):
    result = get_summary(tmp_path / 'empty.db')
    assert result['count'] == 0
    assert result['by_region'] == {}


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
