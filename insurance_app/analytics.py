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
                'maximum': 0.0, 'by_region': {}, 'smokers': 0}
    values = [row['predicted_charges'] for row in rows]
    groups = defaultdict(list)
    for row in rows:
        groups[row['region']].append(row['predicted_charges'])
    return {
        'count': len(rows), 'average': mean(values),
        'minimum': min(values), 'maximum': max(values),
        'smokers': sum(row['smoker'] == 'yes' for row in rows),
        'by_region': {region: mean(amounts) for region, amounts in sorted(groups.items())},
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
        ax.bar(regions, amounts, color='#277DA1')
        ax.set_ylabel('Average predicted charges ($)')
        ax.tick_params(axis='x', labelrotation=15)
    ax.set_title('Average estimate by region (saved demo predictions)')
    fig.tight_layout()
    return fig
