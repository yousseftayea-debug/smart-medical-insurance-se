"""Real people like this in the data (Youssef)."""
import pandas as pd
import pytest
from conftest import SAMPLE_FORM

from insurance_app.similar import similar_people


def test_average_matches_the_csv():
    data = pd.read_csv('insurance.csv').drop_duplicates()
    group = data[(data['smoker'] == 'yes') & data['age'].between(30, 40)]
    result = similar_people({'age': 35, 'smoker': 'yes'})
    assert result['count'] == len(group) == 63
    assert result['average'] == pytest.approx(group['charges'].mean())


def test_age_window_stays_inside_18_to_64():
    result = similar_people({'age': 18, 'smoker': 'no'})
    assert (result['age_low'], result['age_high']) == (18, 23)


def test_smokers_paid_more_than_non_smokers_in_the_data():
    smokers = similar_people({'age': 35, 'smoker': 'yes'})['average']
    non_smokers = similar_people({'age': 35, 'smoker': 'no'})['average']
    assert smokers > non_smokers


def test_similar_people_shown_on_estimate_page(logged_in):
    page = logged_in.post('/', data=SAMPLE_FORM).data
    assert b'Real people like this in the data' in page
    assert b'people aged 30 to 40' in page
