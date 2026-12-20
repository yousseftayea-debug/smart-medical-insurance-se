"""The About page numbers must match the real model (Ahmed)."""
import numpy as np
import pandas as pd
import pytest
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split

from insurance_app import model_info
from insurance_app.predictor import load_model


def test_metrics_match_the_saved_model_on_the_test_split():
    df = pd.read_csv('insurance.csv').drop_duplicates()
    df['sex'] = df['sex'].map({'female': 0, 'male': 1})
    df['smoker'] = df['smoker'].map({'no': 0, 'yes': 1})
    data = pd.get_dummies(df, columns=['region'], drop_first=True, dtype=int)
    X, y = data.drop('charges', axis=1), data['charges']
    X_train, X_test, _, y_test = train_test_split(X, y, test_size=0.20, random_state=42)
    model, columns = load_model()
    predicted = model.predict(X_test[columns])
    assert len(df) == model_info.ROWS_AFTER_CLEANING
    assert (len(X_train), len(X_test)) == (model_info.TRAIN_ROWS, model_info.TEST_ROWS)
    assert r2_score(y_test, predicted) == pytest.approx(model_info.TEST_R2, abs=0.001)
    assert mean_absolute_error(y_test, predicted) == pytest.approx(model_info.TEST_MAE, abs=0.01)
    assert np.sqrt(mean_squared_error(y_test, predicted)) == pytest.approx(model_info.TEST_RMSE, abs=0.01)


def test_about_page_is_public(client):
    page = client.get('/about')
    assert page.status_code == 200
    assert b'About the model' in page.data
    assert b'Affordable Care Act' in page.data