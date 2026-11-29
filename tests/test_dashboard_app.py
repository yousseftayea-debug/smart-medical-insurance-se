"""Dashboard tab callback checks (empty state and three outputs)."""
import importlib


def test_dashboard_empty_state(monkeypatch, tmp_path):
    monkeypatch.setenv('INSURANCE_DB_PATH', str(tmp_path / 'empty.db'))
    ui = importlib.import_module('app')
    text, region_chart, smoker_chart = ui.dashboard_data()
    assert 'No saved predictions yet' in text
    assert region_chart is not None and smoker_chart is not None


def test_dashboard_with_data_returns_metrics(monkeypatch, tmp_path):
    monkeypatch.setenv('INSURANCE_DB_PATH', str(tmp_path / 'demo.db'))
    ui = importlib.import_module('app')
    ui.on_predict(35, 'male', 28.5, 1, 'yes', 'southeast')
    text, _, _ = ui.dashboard_data()
    assert 'Saved predictions: 1' in text
