"""Real people like this in the training data (Phase 2 owner: Youssef).

Shows what people with the same smoking status and a similar age actually paid
in insurance.csv, next to the model estimate. It describes the data; it is not
a prediction and not medical advice.
"""
from functools import lru_cache
from pathlib import Path

import pandas as pd

DATA_FILE = Path(__file__).resolve().parent.parent / 'insurance.csv'
AGE_WINDOW = 5  # years on each side


@lru_cache(maxsize=1)
def load_data():
    """Read insurance.csv once and drop the one duplicate row, like the notebook."""
    return pd.read_csv(DATA_FILE).drop_duplicates()


def similar_people(customer, window=AGE_WINDOW):
    """Average real charges of people with the same smoker status and age ± window."""
    data = load_data()
    age_low, age_high = max(18, customer['age'] - window), min(64, customer['age'] + window)
    group = data[(data['smoker'] == customer['smoker']) & data['age'].between(age_low, age_high)]
    return {
        'count': int(len(group)),
        'average': float(group['charges'].mean()) if len(group) else None,
        'age_low': age_low,
        'age_high': age_high,
        'smoker': customer['smoker'],
    }
