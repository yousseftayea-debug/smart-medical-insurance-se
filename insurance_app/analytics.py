"""Summary calculations and charts for locally saved demo predictions.

Planned feature owner for Phase 1: محمود عاطف (Mahmoud Atef).
"""
import base64
import io
import sqlite3

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

from .storage import init_db


def get_summary(path=None, user_id=None):
    """Return summary metrics, regional and smoker averages over ALL saved rows.

    Phase 2 (Mahmoud): computed with SQL aggregates instead of the latest
    1000 rows, which fixes issue #12. Pass user_id to summarise one user.
    """
    db_file = init_db(path)
    where, params = ('WHERE user_id = ?', (user_id,)) if user_id is not None else ('', ())
    with sqlite3.connect(db_file) as conn:
        count, average, minimum, maximum, smokers = conn.execute(f'''
            SELECT COUNT(*), AVG(predicted_charges), MIN(predicted_charges),
                   MAX(predicted_charges), SUM(smoker = 'yes')
            FROM predictions {where}
        ''', params).fetchone()
        if not count:
            return {'count': 0, 'average': 0.0, 'minimum': 0.0,
                    'maximum': 0.0, 'by_region': {}, 'by_smoker': {}, 'smokers': 0}
        by_region = conn.execute(f'''
            SELECT region, AVG(predicted_charges) FROM predictions {where}
            GROUP BY region ORDER BY region
        ''', params).fetchall()
        by_smoker = conn.execute(f'''
            SELECT smoker, AVG(predicted_charges) FROM predictions {where}
            GROUP BY smoker ORDER BY smoker
        ''', params).fetchall()
    return {
        'count': count, 'average': average, 'minimum': minimum, 'maximum': maximum,
        'smokers': smokers or 0,
        'by_region': dict(by_region),
        'by_smoker': dict(by_smoker),
    }


def figure_to_base64(fig):
    """Turn a matplotlib figure into a base64 PNG string for an HTML img tag."""
    buffer = io.BytesIO()
    fig.savefig(buffer, format='png', dpi=110, bbox_inches='tight')
    plt.close(fig)
    return base64.b64encode(buffer.getvalue()).decode('ascii')


def make_region_chart(summary):
    """Create a simple bar chart of regional mean predictions."""
    fig, ax = plt.subplots(figsize=(7.5, 3.6))
    regions = list(summary['by_region'])
    if not regions:
        ax.text(0.5, 0.5, 'No saved predictions yet',
                horizontalalignment='center', verticalalignment='center',
                transform=ax.transAxes)
        ax.set_xticks([])
        ax.set_yticks([])
    else:
        amounts = [summary['by_region'][region] for region in regions]
        ax.bar(regions, amounts, color='#1E6B57')
        ax.set_ylabel('Average predicted charges ($)')
        ax.tick_params(axis='x', labelrotation=15)
    ax.set_title('Average estimate by region (saved demo predictions)')
    fig.tight_layout()
    return fig


def make_smoker_chart(summary):
    """Create a bar chart of mean predicted charges for smokers vs non-smokers."""
    fig, ax = plt.subplots(figsize=(7.5, 3.6))
    groups = summary.get('by_smoker', {})
    if not groups:
        ax.text(0.5, 0.5, 'No saved predictions yet',
                horizontalalignment='center', verticalalignment='center',
                transform=ax.transAxes)
        ax.set_xticks([])
        ax.set_yticks([])
    else:
        labels = [f'smoker: {status}' for status in groups]
        ax.bar(labels, list(groups.values()), color=['#A8213A' if s == 'yes' else '#7FA89A' for s in groups])
        ax.set_ylabel('Average predicted charges ($)')
    ax.set_title('Average estimate by smoking status (saved demo predictions)')
    fig.tight_layout()
    return fig

def typical_range(charges, error=None):
    """Calculate a typical estimate range (Mahmoud, Phase 2)."""
    from .model_info import TEST_MAE
    error = TEST_MAE if error is None else error
    return {
        'low': max(0.0, charges - error),
        'high': charges + error,
        'error': error
    }