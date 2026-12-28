"""Figures for the README, in Behaa Jumaa's brand colours: greens for structure, pencil orange for people killed.
Uses the Archivo font when it is installed.
Usage: python scripts/04_report_figures.py data/clean/fact_incidents.csv report/figures"""
import os
import sys

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import pandas as pd

INK, GREEN, SOFT, HOT, GRAPH, RULE = '#10302A', '#0F7F5F', '#A9D0BC', '#E8481F', '#55655F', '#C4D3C9'
source, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
d = pd.read_csv(source, keep_default_na=False)  # keeps Namibia's country code "NA" as text
plt.rcParams.update({'font.family': ['Archivo', 'DejaVu Sans'], 'font.size': 12, 'text.color': INK,
                     'axes.edgecolor': RULE, 'xtick.color': GRAPH, 'ytick.color': GRAPH,
                     'xtick.major.size': 0, 'ytick.major.size': 0, 'axes.axisbelow': True,
                     'axes.spines.top': False, 'axes.spines.right': False, 'legend.frameon': False})


def totals(by, rows=d):
    return rows.groupby(by)[['total_affected', 'total_killed']].sum()


def save(fig, name):
    fig.tight_layout()
    fig.savefig(f'{out}/{name}.png', dpi=200)
    plt.close(fig)


def columns_by_year(t, size):
    fig, ax = plt.subplots(figsize=size)
    ax.bar(t.index, t.total_affected, color=SOFT, width=.72, label='Affected')
    ax.bar(t.index, t.total_killed, color=HOT, width=.36, label='Killed')
    ax.grid(axis='y', color='#E3EBE6')
    ax.spines['left'].set_visible(False)
    ax.legend(loc='upper left', ncols=2)
    return fig, ax


def bars(t, name, size, label, killed=True):
    """Horizontal bars, first row at the top; label(row) writes the text after each bar."""
    fig, ax = plt.subplots(figsize=size)
    ax.barh(t.index, t.total_affected, color=SOFT if killed else GREEN, height=.62, label='Affected')
    if killed:
        ax.barh(t.index, t.total_killed, color=HOT, height=.62, label='Killed')
        ax.legend(loc='lower right')
    for i, row in enumerate(t.itertuples()):
        ax.text(row.total_affected + t.total_affected.max() * .01, i, label(row), va='center')
    ax.invert_yaxis()
    ax.set_xlim(0, t.total_affected.max() * 1.22)
    ax.xaxis.set_visible(False)
    ax.spines[['left', 'bottom']].set_visible(False)
    ax.tick_params(axis='y', labelcolor=INK)
    save(fig, name)


# 1 affected and killed per year
year = totals('year')
fig, ax = columns_by_year(year, (9, 3.9))
peak = year.total_affected.idxmax()
ax.annotate(f'{peak} peak: {year.total_affected[peak]} affected,\n{year.total_killed[peak]} killed',
            (peak - .4, year.total_affected[peak] - 5), (peak - 9.5, year.total_affected[peak] - 45),
            arrowprops=dict(arrowstyle='-', color=GRAPH), fontweight='semibold')
ax.set_xticks(range(1997, 2025, 3))
save(fig, 'fig1_trend')

# 2 ten countries with the most people affected
country = totals('country').nlargest(10, 'total_affected').rename(index={
    'Occupied Palestinian Territory': 'Occupied Palestinian Terr.', 'Occupied Palestinian Territories': 'Occupied Palestinian Terr.'})
bars(country, 'fig2_countries', (9, 4.4), lambda r: f'{r.total_affected:,}')

# 3 type of attack
attack = totals('attack_category').sort_values('total_affected', ascending=False)
bars(attack, 'fig3_attack', (9, 3.3), lambda r: f'{r.total_affected:,}, {r.total_killed / r.total_affected:.0%} killed')

# 4 organisation type
org = d[['ingo', 'nngo', 'un', 'nrcs_and_ifrc', 'icrc', 'other']].sum().to_frame('total_affected')
org.index = ['INGO', 'National NGO', 'UN', 'Red Cross/Crescent NS & IFRC', 'ICRC', 'Other']
bars(org, 'fig4_org', (9, 3.3), lambda r: f'{r.total_affected:,} ({r.total_affected / d.total_affected.sum():.0%})', killed=False)

# 5 Syria by year
syria = totals('year', d[d.country.str.startswith('Syria')])
fig, ax = columns_by_year(syria, (9, 3.3))
ax.set_xticks(syria.index)
save(fig, 'fig5_syria')
print(year.total_affected.sum(), year.total_killed.sum(), country, attack, org, syria, sep='\n')
