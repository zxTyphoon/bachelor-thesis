import os
import pandas as pd

# --- Pfad und Konfiguration ---
file_path = 'docs/excel/BA-Versuch.xlsx'
output_dir = 'docs/excel/md'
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
    'Zusammenfassung', 'Anforderung',
    'Erfüllt/Teilweise/Nicht erfüllt',
    'Begründung', 'Textzitat/Nachweis'
]

# --- Einlesen ---
raw_sheets = pd.read_excel(file_path, sheet_name=None, header=None, engine='openpyxl')
sheet_order = list(raw_sheets.keys())

# --- Extraktion in Tabellenstruktur ---
tables_by_sheet = {}
for sheet_name, raw in raw_sheets.items():
    tables_by_sheet[sheet_name] = {}
    for br, row_count in block_specs:
        for cs in col_starts:
            name_cell = raw.iat[br, cs]
            if pd.isna(name_cell):
                continue
            tbl_name = str(name_cell).strip()
            if tbl_name not in table_names:
                continue
            # Datenbereich definieren
            data_start = br + 2
            data_end = data_start + row_count
            block = raw.iloc[data_start:data_end, cs:cs+5].copy()
            block.columns = header_labels
            block = block[block['Anforderung'].notna()]
            
            # Einfache Tabelle mit Erfüllungsgrad
            df = block[['Anforderung', 'Erfüllt/Teilweise/Nicht erfüllt']].set_index('Anforderung')
            tables_by_sheet[sheet_name][tbl_name] = df['Erfüllt/Teilweise/Nicht erfüllt']

# --- Generiere Markdown-Matrizen und speichere ---
os.makedirs(output_dir, exist_ok=True)
for tbl_name in table_names:
    # Baue DataFrame: Zeilen Anforderungen, Spalten Sheets
    df_matrix = pd.DataFrame({
        sheet: tables_by_sheet[sheet].get(tbl_name, pd.Series(dtype=object))
        for sheet in sheet_order
    })
    df_matrix.index.name = 'Anforderung'
    
    # Markdown generieren
    md = df_matrix.to_markdown()
    file_path_md = os.path.join(output_dir, f"{tbl_name}.md")
    with open(file_path_md, 'w', encoding='utf-8') as f:
        f.write(f"# {tbl_name}\n\n")
        f.write(md + "\n")
    
print("Fertig: Markdown-Matrizen für alle Tabellen erstellt.")
