"""Small integration checks for the Gradio button callback and database."""
import importlib


def test_predict_callback_saves_record(monkeypatch, tmp_path):
    monkeypatch.setenv('INSURANCE_DB_PATH', str(tmp_path / 'demo.db'))
    from insurance_app.storage import count_predictions
    ui = importlib.import_module('app')
    response = ui.on_predict(35, 'male', 28.5, 1, 'no', 'southeast')
    assert 'Estimated yearly charges' in response
    assert count_predictions() == 1
    assert len(ui.history_table()) == 1


def test_compare_callback_returns_two_rows(monkeypatch, tmp_path):
    monkeypatch.setenv('INSURANCE_DB_PATH', str(tmp_path / 'demo.db'))
    ui = importlib.import_module('app')
    result, message = ui.on_compare(
        35, 'male', 25.0, 1, 'no', 'southeast',
        35, 'male', 32.0, 1, 'no', 'southeast',
    )
    assert len(result) == 2
    assert 'Scenario B' in message or 'same' in message
