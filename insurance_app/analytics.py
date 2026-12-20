"""Summary calculations and charts for locally saved demo predictions.

Planned feature owner for Phase 1: محمود عاطف (Mahmoud Atef).
"""
from collections import defaultdict
from statistics import mean

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

from .storage import get_history


def get_summary(path=None):
    """Return summary metrics and regional averages from saved records."""
    # Query a maximum of 1000 demo records, matching the current Phase 1 scope.
    rows = get_history(limit=1000, path=path)
    if not rows:
        return {'count': 0, 'average': 0.0, 'minimum': 0.0,
                'maximum': 0.0, 'by_region': {}, 'by_smoker': {}, 'smokers': 0}
    values = [row['predicted_charges'] for row in rows]
    groups = defaultdict(list)
    smoker_groups = defaultdict(list)
    for row in rows:
        groups[row['region']].append(row['predicted_charges'])
        smoker_groups[row['smoker']].append(row['predicted_charges'])
    return {
        'count': len(rows), 'average': mean(values),
        'minimum': min(values), 'maximum': max(values),
        'smokers': sum(row['smoker'] == 'yes' for row in rows),
        'by_region': {region: mean(amounts) for region, amounts in sorted(groups.items())},
        'by_smoker': {status: mean(amounts) for status, amounts in sorted(smoker_groups.items())},
    }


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
