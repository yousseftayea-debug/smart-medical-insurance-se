"""Smart Medical Insurance Prediction — Software Engineering Phase 1 demo.

To run: python app.py
To run locally, not on a public Gradio share link: app.launch()
"""
import html
import os

import gradio as gr
import matplotlib
import pandas as pd

from insurance_app.analytics import get_summary, make_region_chart, make_smoker_chart
from insurance_app.comparison import compare, comparison_message
from insurance_app.predictor import format_customer_summary, predict, validate_customer
from insurance_app.storage import export_history_csv, get_history, init_db, save_prediction

HISTORY_COLUMNS = [
    'ID', 'Created (UTC)', 'Age', 'Sex', 'BMI', 'Children',
    'Smoker', 'Region', 'Prediction ($)',
]

# Quiet, label-like charts: no top/right frame, light grid, muted text.
matplotlib.rcParams.update({
    'axes.spines.top': False,
    'axes.spines.right': False,
    'axes.edgecolor': '#D3DDDA',
    'axes.labelcolor': '#5B6B70',
    'axes.titlecolor': '#17242B',
    'axes.titleweight': 'bold',
    'axes.titlelocation': 'left',
    'axes.grid': True,
    'axes.grid.axis': 'y',
    'grid.color': '#E6ECEA',
    'xtick.color': '#5B6B70',
    'ytick.color': '#5B6B70',
    'figure.facecolor': 'white',
})

THEME = gr.themes.Base(
    primary_hue=gr.themes.colors.emerald,
    font=[gr.themes.GoogleFont('Atkinson Hyperlegible'), 'system-ui', 'sans-serif'],
    radius_size=gr.themes.sizes.radius_sm,
).set(
    body_background_fill='#F4F7F6',
    body_background_fill_dark='#101A1E',
    body_text_color='#17242B',
    body_text_color_dark='#E6EEEB',
    body_text_color_subdued='#5B6B70',
    body_text_color_subdued_dark='#9AABA6',
    block_background_fill='#FFFFFF',
    block_background_fill_dark='#16242A',
    block_border_color='#D3DDDA',
    block_border_color_dark='#2A3B41',
    block_shadow='none',
    block_label_text_color='#5B6B70',
    block_title_text_color='#17242B',
    border_color_primary='#D3DDDA',
    border_color_primary_dark='#2A3B41',
    input_background_fill='#FFFFFF',
    input_background_fill_dark='#101A1E',
    input_border_color='#C3CFCB',
    input_border_color_focus='#1E6B57',
    slider_color='#1E6B57',
    checkbox_background_color_selected='#1E6B57',
    checkbox_border_color_selected='#1E6B57',
    color_accent='#1E6B57',
    color_accent_soft='#E3EFEA',
    color_accent_soft_dark='#1D3A33',
    button_primary_background_fill='#1E6B57',
    button_primary_background_fill_hover='#17584A',
    button_primary_background_fill_hover_dark='#3A9C81',
    button_primary_text_color_dark='#FFFFFF',
    button_primary_background_fill_dark='#2E8A71',
    button_primary_text_color='#FFFFFF',
    button_secondary_background_fill='#FFFFFF',
    button_secondary_background_fill_dark='#16242A',
    button_secondary_border_color='#C3CFCB',
    button_secondary_text_color='#17242B',
    button_secondary_text_color_dark='#E6EEEB',
)

CSS = """
.gradio-container { max-width: 1120px !important; margin: 0 auto !important; }
body, .gradio-container { font-variant-numeric: tabular-nums; }

/* Header: plain, left-aligned, no banner */
.app-head { padding: 28px 4px 6px; }
.app-head h1 { font-size: 2rem; line-height: 1.15; font-weight: 700; margin: 0 0 6px; letter-spacing: -0.01em; }
.app-head p { margin: 0; color: var(--body-text-color-subdued); max-width: 66ch; line-height: 1.5; }

/* Tabs read as a simple text nav */
.tab-wrapper button[role="tab"] { font-size: 1rem; font-weight: 700; }
.tab-wrapper button[role="tab"][aria-selected="true"] { color: #1E6B57; border-color: #1E6B57; }

/* The estimate slip: the one memorable element */
.slip { background: #FFFFFF; border: 1px solid #D3DDDA; border-left: 6px solid #1E6B57;
        border-radius: 4px; padding: 26px 28px 22px; }
.slip-label { color: #5B6B70; font-size: 1rem; margin: 0; }
.slip-figure { font-size: clamp(2.6rem, 6vw, 4rem); font-weight: 700; line-height: 1.05;
               color: #1E6B57; margin: 6px 0 4px; letter-spacing: -0.02em; }
.slip-mark { display: inline-block; margin: 6px 0 14px; padding: 3px 10px; border: 2px solid #A8213A;
             color: #A8213A; font-weight: 700; border-radius: 3px; transform: rotate(-2deg); }
.slip-profile { border-top: 1px dashed #C3CFCB; margin: 12px 0 0; padding-top: 12px; line-height: 1.55; color: #17242B; }
.slip-foot, .slip-foot p { color: #5B6B70 !important; font-size: 0.9rem; margin: 10px 0 0; }
button.quiet-btn { background: #FFFFFF !important; border: 1px solid #C3CFCB !important; color: #17242B !important; }
button.quiet-btn:hover { border-color: #1E6B57 !important; color: #1E6B57 !important; }
button:focus-visible { outline: 3px solid #1E6B57; outline-offset: 2px; }
.slip-empty { border-left-color: #C3CFCB; }
.slip-empty .slip-figure { color: #C3CFCB; }

/* Dashboard: one ruled strip, not four cards */
.stat-lede { font-size: 1.15rem; font-weight: 700; margin: 4px 0 10px; }
.stats { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); border: 1px solid #D3DDDA;
         border-radius: 4px; background: #FFFFFF; }
.stats > div { padding: 14px 18px; border-left: 1px solid #D3DDDA; }
.stats > div:first-child { border-left: 0; }
.stats .v { display: block; font-size: 1.6rem; font-weight: 700; color: #17242B; }
.stats .l { color: #5B6B70; }
.empty-note { border: 1px dashed #C3CFCB; border-radius: 4px; padding: 18px 20px; background: #FFFFFF; }
.empty-note strong { display: block; font-size: 1.15rem; margin-bottom: 4px; }

/* Comparison message as a quiet callout */
.compare-msg { border-left: 4px solid #1E6B57; padding: 4px 0 4px 16px; }

@media (max-width: 720px) {
  .stats { grid-template-columns: repeat(2, minmax(0, 1fr)); }
  .stats > div:nth-child(3) { border-left: 0; }
  .stats > div:nth-child(n+3) { border-top: 1px solid #D3DDDA; }
  .slip { padding: 20px; }
}
.dark .slip, .dark .stats, .dark .empty-note { background: #16242A; border-color: #2A3B41; }
.dark .slip-profile, .dark .stats .v { color: #E6EEEB; }
.dark .slip-figure { color: #4FB394; }
"""

EMPTY_SLIP = (
    '<div class="slip slip-empty">'
    '<p class="slip-label">Estimated yearly charges</p>'
    '<p class="slip-figure">$ —</p>'
    '<p class="slip-foot">Set the details on the left, then press Estimate and save.</p>'
    '</div>'
)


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


def estimate_slip(charges, customer):
    """HTML 'label' showing the estimate and the validated profile it used."""
    summary = html.escape(format_customer_summary(customer).replace('**', ''))
    summary = summary.replace('Profile used:', '<strong>Profile used:</strong>', 1)
    mark = '<span class="slip-mark">Smoker</span>' if customer['smoker'] == 'yes' else ''
    return (
        '<div class="slip">'
        '<p class="slip-label">Estimated yearly charges</p>'
        f'<p class="slip-figure">${charges:,.2f}</p>'
        f'{mark}'
        f'<p class="slip-profile">{summary}</p>'
        '<p class="slip-foot">Saved to local demo history. A model estimate, not a real premium.</p>'
        '</div>'
    )


def on_predict(*values):
    try:
        customer = validate_customer(**make_customer(values))
        charges = predict(customer)
        save_prediction(customer, charges)
        return estimate_slip(charges, customer)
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
        empty = ('<div class="empty-note"><strong>No saved predictions yet</strong>'
                 'Make an estimate in the Estimate tab, then press Refresh statistics.</div>')
        return empty, make_region_chart(summary), make_smoker_chart(summary)
    stats = [
        (f"${summary['average']:,.0f}", 'Average estimate'),
        (f"${summary['minimum']:,.0f}", 'Lowest'),
        (f"${summary['maximum']:,.0f}", 'Highest'),
        (str(summary['smokers']), 'Smoker profiles'),
    ]
    cells = ''.join(f'<div><span class="v">{v}</span><span class="l">{label}</span></div>'
                    for v, label in stats)
    metrics = (f'<p class="stat-lede">Saved predictions: {summary["count"]}</p>'
               f'<div class="stats">{cells}</div>')
    return metrics, make_region_chart(summary), make_smoker_chart(summary)


def create_app():
    init_db()
    with gr.Blocks(title='Smart Medical Insurance') as demo:
        gr.HTML(
            '<header class="app-head">'
            '<h1>Smart Medical Insurance</h1>'
            '<p>Estimate yearly medical charges for a sample profile, compare two profiles, '
            'and review what has been saved. Educational estimates from a course model, '
            'not real premiums or medical advice.</p>'
            '</header>'
        )
        with gr.Tabs():
            with gr.Tab('Estimate'):
                with gr.Row(equal_height=False):
                    with gr.Column(scale=5):
                        prediction_inputs = customer_fields('')
                        predict_btn = gr.Button('Estimate and save', variant='primary')
                    with gr.Column(scale=7):
                        prediction_text = gr.HTML(EMPTY_SLIP)
                predict_btn.click(on_predict, inputs=prediction_inputs, outputs=prediction_text)

            with gr.Tab('History'):
                gr.Markdown('Saved sample estimates, newest first.')
                with gr.Row():
                    hist_btn = gr.Button('Refresh history', elem_classes='quiet-btn')
                    export_btn = gr.Button('Download history as CSV', elem_classes='quiet-btn')
                hist_output = gr.Dataframe(
                    value=history_table(), interactive=False,
                    label='Saved estimates', wrap=True,
                )
                export_file = gr.File(label='CSV file', interactive=False)
                hist_btn.click(history_table, outputs=hist_output)
                export_btn.click(on_export_history, outputs=export_file)

            with gr.Tab('Compare'):
                gr.Markdown('Change a few details between two sample profiles to see how the estimate moves.')
                with gr.Row():
                    with gr.Column():
                        gr.Markdown('### Scenario A')
                        scenario_a_inputs = customer_fields('A: ', default_bmi=25.0)
                    with gr.Column():
                        gr.Markdown('### Scenario B')
                        scenario_b_inputs = customer_fields('B: ', default_bmi=32.0)
                compare_btn = gr.Button('Compare scenarios', variant='primary')
                with gr.Row(equal_height=False):
                    with gr.Column(scale=5):
                        compare_output = gr.Dataframe(label='Estimates', interactive=False)
                    with gr.Column(scale=7):
                        compare_text = gr.Markdown(elem_classes='compare-msg')
                compare_btn.click(on_compare,
                                  inputs=scenario_a_inputs + scenario_b_inputs,
                                  outputs=[compare_output, compare_text])

            with gr.Tab('Dashboard'):
                with gr.Row():
                    stats_btn = gr.Button('Refresh statistics', elem_classes='quiet-btn', scale=0, min_width=200)
                stats_text = gr.HTML('<p class="slip-foot">Press Refresh statistics to load the latest numbers.</p>')
                with gr.Row():
                    stats_plot = gr.Plot(label='Average estimate by region', show_label=False)
                    smoker_plot = gr.Plot(label='Average estimate by smoking status', show_label=False)
                stats_btn.click(dashboard_data, outputs=[stats_text, stats_plot, smoker_plot])
        gr.Markdown(
            'Model: Polynomial Regression trained in the ML course. Data stays in a local '
            'SQLite file. Use sample profiles only.',
            elem_classes='slip-foot',
        )
    return demo


app = create_app()

if __name__ == '__main__':
    app.launch(server_name=os.getenv('GRADIO_SERVER_NAME', '127.0.0.1'),
               server_port=int(os.getenv('PORT', '7860')),
               theme=THEME, css=CSS)
