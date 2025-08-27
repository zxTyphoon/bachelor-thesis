import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap, BoundaryNorm
import textwrap

# --- 1) Excel-Pfad und Namen ---
file_path = 'docs/excel/BA-Versuch.xlsx'
table_names = [
    'credit-limit_guideline', 'credit-limit_guideline_flowchart',
    'payment-terms_guideline', 'payment-terms_guideline_flowchart',
    'purchasing_guideline', 'purchasing_guideline_flowchart',
    'travel_policy', 'travel_policy_flowchart',
    'credit-limit_guideline_f', 'credit-limit_guideline_flowchart_f',
    'payment-terms_guideline_f', 'payment-terms_guideline_flowchart_f',
    'purchasing_guideline_f', 'purchasing_guideline_flowchart_f',
    'travel_policy_f', 'travel_policy_flowchart_f'
]
block_specs = [
    (3, 10), (16, 10), (29, 9), (41, 9),
    (53, 16), (72, 16), (91, 13), (107, 13)
]
col_starts = [0, 6]
header_labels = [
    'Zusammenfassung',
    'Anforderung',
    'Erfüllt/Teilweise/Nicht erfüllt',
    'Begründung',
    'Textzitat/Nachweis'
]
value_map = {'Nicht erfüllt': 0, 'Teilweise': 1, 'Erfüllt': 2}

# --- 2) Farbschema und Norm für alle Plots ---
colors = ['#d73027', '#fee08b', '#1a9850']  # Rot, Gelb, Grün
cmap = ListedColormap(colors)
norm = BoundaryNorm([0,1,2,3], ncolors=cmap.N)

# --- 3) Daten einlesen und Tabellen extrahieren (wie gehabt) ---
raw_sheets = pd.read_excel(file_path, sheet_name=None, header=None, engine='openpyxl')
tables_by_sheet = {}
for sheet, raw in raw_sheets.items():
    tables_by_sheet[sheet] = {}
    for br, row_count in block_specs:
        for cs in col_starts:
            name = str(raw.iat[br, cs]).strip()
            if name not in table_names:
                continue
            header_row = br + 1
            data_start = br + 2
            data_end = data_start + row_count
            block = raw.iloc[data_start:data_end, cs:cs+5].copy()
            block.columns = header_labels
            block = block[block['Anforderung'].notna()]
            tables_by_sheet[sheet][name] = block[[
                'Anforderung', 'Erfüllt/Teilweise/Nicht erfüllt'
            ]]

# --- 4) Heatmaps plotten---
sheet_order = list(raw_sheets.keys())
for tbl in table_names:
    reqs = list(tables_by_sheet[sheet_order[0]][tbl]['Anforderung'])
    n_reqs = len(reqs)
    n_sheets = len(sheet_order)

    wrap_width = 75
    wrapped_labels = [
    "\n".join(textwrap.wrap(label, wrap_width))
    for label in reqs
]

    mat_num = np.full((n_reqs, n_sheets), np.nan, dtype=float)
    mat_cat = np.empty((n_reqs, n_sheets), dtype=object)

    for j, sheet in enumerate(sheet_order):
        df = tables_by_sheet[sheet][tbl].set_index('Anforderung')
        for i, req in enumerate(reqs):
            cat = df.at[req, 'Erfüllt/Teilweise/Nicht erfüllt']
            mat_cat[i, j] = cat
            mat_num[i, j] = value_map.get(cat, np.nan)

    col_width = 0.1
    row_height = 0.1
    fig_w = col_width * n_sheets + 1.0   # +1 für Y-Labels
    fig_h = max(4, row_height * n_reqs)
    fig, ax = plt.subplots(figsize=(fig_w, fig_h))

    im = ax.imshow(mat_num, aspect='auto', cmap=cmap, norm=norm)

    ax.set_xticks(np.arange(n_sheets))
    ax.set_xticklabels(sheet_order, rotation=45, ha='right')
    ax.set_yticks(np.arange(n_reqs))
    ax.set_yticklabels(wrapped_labels)

    # Annotation der Kategorien
    for (i, j), _ in np.ndenumerate(mat_num):
        ax.text(j, i, mat_cat[i, j], ha='center', va='center')

    ax.set_title(f'{tbl}')

    fig.subplots_adjust(left=0.55, right=0.95, top=0.95, bottom=0.20)
    plt.show()
