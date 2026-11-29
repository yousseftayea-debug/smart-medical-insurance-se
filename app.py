"""Smart Medical Insurance Prediction — Software Engineering Phase 1 demo.

To run: python app.py
To run locally, not on a public Gradio share link: app.launch()
"""
import os

import gradio as gr
import pandas as pd

from insurance_app.analytics import get_summary, make_region_chart, make_smoker_chart
from insurance_app.comparison import compare, comparison_message
from insurance_app.predictor import format_customer_summary, predict, validate_customer
from insurance_app.storage import export_history_csv, get_history, init_db, save_prediction

HISTORY_COLUMNS = [
    'ID', 'Created (UTC)', 'Age', 'Sex', 'BMI', 'Children',
    'Smoker', 'Region', 'Prediction ($)',
]


def customer_fields(prefix, default_bmi=28.5):
    """Draw the same input fields for prediction and comparison tabs."""
    return [
        gr.Slider(18, 64, 35, step=1, label=f'{prefix}Age'),
        gr.Radio(['female', 'male'], value='male', label=f'{prefix}Sex'),
        gr.Slider(16, 54, default_bmi, step=0.1, label=f'{prefix}BMI'),
        gr.Slider(0, 5, 1, step=1, label=f'{prefix}Number of children'),
        gr.Radio(['no', 'yes'], value='no', label=f'{prefix}Smoker'),
        gr.Dropdown(['northeast', 'northwest', 'southeast', 'southwest'],
                    value='southeast', label=f'{prefix}Region'),
    ]


def make_customer(values):
    return dict(zip(('age', 'sex', 'bmi', 'children', 'smoker', 'region'), values))


def on_predict(*values):
    try:
        customer = validate_customer(**make_customer(values))
        charges = predict(customer)
        save_prediction(customer, charges)
        return (
            f'### Estimated yearly charges: **${charges:,.2f}**\n\n'
            f'{format_customer_summary(customer)}\n\n'
            'Saved to local demo history.'
        )
    except ValueError as error:
        raise gr.Error(str(error)) from error


def history_table():
    records = get_history()
    if not records:
        return pd.DataFrame(columns=HISTORY_COLUMNS)
    rows = [[
        r['id'], r['created_at'], r['age'], r['sex'], r['bmi'],
        r['children'], r['smoker'], r['region'], round(r['predicted_charges'], 2),
    ] for r in records]
    return pd.DataFrame(rows, columns=HISTORY_COLUMNS)


def on_export_history():
    """Create a CSV of recent saved predictions for the History tab download."""
    try:
        return str(export_history_csv())
    except ValueError as error:
        raise gr.Error(str(error)) from error


def on_compare(*values):
    try:
        result = compare(make_customer(values[:6]), make_customer(values[6:]))
    except ValueError as error:
        raise gr.Error(str(error)) from error
    df = pd.DataFrame([
        {'Scenario': 'A', 'Prediction ($)': round(result['charges_a'], 2)},
        {'Scenario': 'B', 'Prediction ($)': round(result['charges_b'], 2)},
    ])
    return df, comparison_message(result)


def dashboard_data():
    summary = get_summary()
    if summary['count'] == 0:
        empty = ('### No saved predictions yet\n'
                 'Make a prediction in the **Predict** tab, then press Refresh statistics.')
        return empty, make_region_chart(summary), make_smoker_chart(summary)
    metrics = (
        f"### Saved predictions: {summary['count']}\n"
        f"**Average:** ${summary['average']:,.2f}  |  "
        f"**Lowest:** ${summary['minimum']:,.2f}  |  "
        f"**Highest:** ${summary['maximum']:,.2f}  |  "
        f"**Smoker scenarios:** {summary['smokers']}"
    )
    return metrics, make_region_chart(summary), make_smoker_chart(summary)


def create_app():
    init_db()
    with gr.Blocks(title='Smart Medical Insurance System') as demo:
        gr.Markdown(
            '# 🏥 Smart Medical Insurance Prediction System\n'
            'Software Engineering — Phase 1 working demonstration.  '
            '**Educational predictions only; not real policy prices.**'
        )
        with gr.Tabs():
            with gr.Tab('1. Predict'):
                gr.Markdown('Enter a **sample** customer profile. Click Predict to save the result locally.')
                prediction_inputs = customer_fields('')
                predict_btn = gr.Button('Predict & save', variant='primary')
                prediction_text = gr.Markdown('The prediction will appear here.')
                predict_btn.click(on_predict, inputs=prediction_inputs, outputs=prediction_text)

            with gr.Tab('2. History'):
                gr.Markdown('Recent saved demo predictions (newest first).')
                hist_btn = gr.Button('Refresh history')
                hist_output = gr.Dataframe(
                    value=history_table(), interactive=False,
                    label='Prediction history', wrap=True,
                )
                hist_btn.click(history_table, outputs=hist_output)
                export_btn = gr.Button('Download history as CSV')
                export_file = gr.File(label='CSV export', interactive=False)
                export_btn.click(on_export_history, outputs=export_file)

            with gr.Tab('3. Compare'):
                gr.Markdown('Compare **two hypothetical profiles** side by side.')
                with gr.Row():
                    with gr.Column():
                        gr.Markdown('### Scenario A')
                        scenario_a_inputs = customer_fields('A — ', default_bmi=25.0)
                    with gr.Column():
                        gr.Markdown('### Scenario B')
                        scenario_b_inputs = customer_fields('B — ', default_bmi=32.0)
                compare_btn = gr.Button('Compare scenarios', variant='primary')
                compare_output = gr.Dataframe(label='Comparison', interactive=False)
                compare_text = gr.Markdown()
                compare_btn.click(on_compare,
                                  inputs=scenario_a_inputs + scenario_b_inputs,
                                  outputs=[compare_output, compare_text])

            with gr.Tab('4. Dashboard'):
                gr.Markdown('Summary of saved demo predictions; press Refresh after making new predictions.')
                stats_btn = gr.Button('Refresh statistics')
                stats_text = gr.Markdown('Press Refresh statistics to see the latest values.')
                stats_plot = gr.Plot(label='Regional averages')
                smoker_plot = gr.Plot(label='Smoker vs non-smoker averages')
                stats_btn.click(dashboard_data, outputs=[stats_text, stats_plot, smoker_plot])
        gr.Markdown(
            'Model: existing Polynomial Regression trained for the ML coursework. '
            'Uses a local SQLite database. Do not enter real customer or patient information.'
        )
    return demo


app = create_app()

if __name__ == '__main__':
    app.launch(server_name=os.getenv('GRADIO_SERVER_NAME', '127.0.0.1'),
               server_port=int(os.getenv('PORT', '7860')))
