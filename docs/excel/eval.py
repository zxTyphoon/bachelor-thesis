import re, io, pathlib
import pandas as pd
import matplotlib.pyplot as plt

# --------------------------------------------------
# 0. Datei laden
# --------------------------------------------------
FILE = "docs/excel/md/zusammen.md"   # Pfad ggf. anpassen
text = pathlib.Path(FILE).read_text(encoding="utf-8")

# --------------------------------------------------
# 1. Header + Tabelle gemeinsam erfassen
# --------------------------------------------------
block_re = re.compile(
    r'^\s*(?P<header>#+[^\n\r]*)\s*[\r\n]+'
    r'(?P<table>(?:^\s*\|.*(?:\n|\r\n))+)',
    flags=re.MULTILINE
)
dash_row  = re.compile(r'^\|\s*:?-+\s*(\|\s*:?-+\s*)+\|?\s*$')
dfs, labels = [], []

for match in block_re.finditer(text):
    header = match.group('header').strip()
    tbl    = match.group('table')
    lines  = [ln.rstrip() for ln in tbl.strip().splitlines()]
    lines  = [ln for ln in lines if not dash_row.match(ln)]
    t_clean = '\n'.join(lines)

    df = pd.read_csv(io.StringIO(t_clean), sep='|', engine='python', skipinitialspace=True)
    if df.columns[0]  == "": df = df.drop(columns=df.columns[0])
    if df.columns[-1] == "": df = df.drop(columns=df.columns[-1])
    df.columns = df.columns.str.strip().str.replace(r'\.\d+$', '', regex=True)

    dfs.append(df)
    labels.append('flow' if '_flowchart' in header.lower() else 'nonflow')

# --------------------------------------------------
# 2. Hilfsfunktionen & Modellspalten bestimmen
# --------------------------------------------------
def base(col):
    return col.split('.', 1)[0].strip()

non_model = {base(c) for c in ["#", "Requirement", "Anforderung", "Musterlösung", "Soll"]}

all_rows = pd.concat(dfs, ignore_index=True)
all_rows = all_rows.loc[:, ~all_rows.columns.str.startswith("Unnamed")]

model_map = {}
for c in all_rows.columns:
    b = base(c)
    if b not in non_model and b not in model_map:
        model_map[b] = c
model_cols = list(model_map.values())

def evaluate(subset):
    n_tab  = len(subset)
    total  = sum(len(df) for df in subset)
    hits_tot   = {m: 0 for m in model_cols}
    max_errors = {m: 0 for m in model_cols}

    for df in subset:
        gold = df["Musterlösung"].str.strip().str.lower()
        for m in model_cols:
            pred  = df[m].astype(str).str.strip().str.lower()
            wrong = ~((gold == pred) | ((gold == "nicht erfüllt") & (pred == "teilweise")))
            errs  = wrong.sum()
            hits_tot[m]   += len(df) - errs
            max_errors[m]  = max(max_errors[m], errs)

    rows = []
    for m in model_cols:
        errors = total - hits_tot[m]
        rows.append({
            "Modell": m,
            "Treffer": hits_tot[m],
            "Fehler": errors,
            "Max Fehler/Tabelle": max_errors[m],
            "Genauigkeit": round(hits_tot[m] / total * 100, 1)
        })
    return pd.DataFrame(rows).sort_values("Genauigkeit", ascending=False)

# --------------------------------------------------
# 3. Auswertungen erzeugen
# --------------------------------------------------
overall_stats = evaluate(dfs)
flow_stats    = evaluate([d for d, lab in zip(dfs, labels) if lab == 'flow'])
nonflow_stats = evaluate([d for d, lab in zip(dfs, labels) if lab == 'nonflow'])

# --------------------------------------------------
# 4. Fehler-Erkennung in den Gold-Fehlern
# --------------------------------------------------
gold_error_values = {"teilweise", "nicht erfüllt"}
gold_error_mask = all_rows["Musterlösung"].str.strip().str.lower().isin(gold_error_values)
gold_errors_total = gold_error_mask.sum()

error_detection = []
for m in model_cols:
    pred_error_mask = all_rows[m].astype(str).str.strip().str.lower().isin(gold_error_values)
    found_errors = (gold_error_mask & pred_error_mask).sum()
    error_detection.append({
        "Modell": m,
        "Gold-Fehler gesamt": gold_errors_total,
        "Gefundene Fehler": found_errors,
        "Recall Fehler (%)": round(found_errors / gold_errors_total * 100, 1)
    })

error_detection_df = (
    pd.DataFrame(error_detection)
      .sort_values("Recall Fehler (%)", ascending=False)
)

# --------------------------------------------------
# 5. False Positives pro Modell (optional)
# --------------------------------------------------
error_categories = {"teilweise", "nicht erfüllt"}
gold_non_err = ~all_rows["Musterlösung"].str.strip().str.lower().isin(error_categories)

false_pos = {}
for m in model_cols:
    pred_err = all_rows[m].astype(str).str.strip().str.lower().isin(error_categories)
    false_pos[m] = int((gold_non_err & pred_err).sum())

fp_df = (
    pd.DataFrame.from_dict(false_pos, orient="index", columns=["False Positives"])
      .rename_axis("Modell")
      .reset_index()
      .sort_values("False Positives", ascending=False)
)

# --------------------------------------------------
# 6. Konsens False Positives (mindestens 3 Modelle)
# --------------------------------------------------
possible_desc_cols = ["Requirement", "Anforderung", "#"]
desc_col = next((c for c in possible_desc_cols if c in all_rows.columns), None)
if desc_col is None:
    raise ValueError(f"Keine der Spalten {possible_desc_cols} in all_rows gefunden")

# Masks für jedes Modell, ob es dort einen Fehler meldet
error_categories = {"teilweise", "nicht erfüllt"}
err_masks = {
    m: all_rows[m].astype(str).str.strip().str.lower().isin(error_categories)
    for m in model_cols
}
err_df = pd.DataFrame(err_masks)

# Konsens-Maske: mindestens 3 Modelle melden Fehler
consensus_mask = err_df.sum(axis=1) >= 3

# Nur dort, wo die Musterlösung KEIN Fehler hat:
gold_non_err = ~all_rows["Musterlösung"].str.strip().str.lower().isin(error_categories)
consensus_fp_mask = gold_non_err & consensus_mask

# Zählung und Anteil
count_consensus = int(consensus_fp_mask.sum())
total_non_err   = int(gold_non_err.sum())
recall_consensus = round(count_consensus / total_non_err * 100, 1)

print(f"\nFalse Positives mit Konsens (≥3 Modelle): {count_consensus} von {total_non_err} ({recall_consensus} %)")

# Beispiele ausgeben, falls vorhanden
if count_consensus > 0:
    examples = all_rows.loc[
        consensus_fp_mask,
        [desc_col, "Musterlösung"] + model_cols
    ].head(5)
    print("\nBeispiele für Konsens-Falschalarme (erste 5):")
    print(examples.to_string(index=False))
else:
    print("\nEs gibt keine Fälle, in denen mindestens 3 Modelle gleichzeitig fälschlicherweise einen Fehler melden.")

# --------------------------------------------------
# 7. Konsens bei Gold-Fehlern (mindestens 3 Modelle einig)
# --------------------------------------------------
gold_error_mask = all_rows["Musterlösung"].str.strip().str.lower().isin(error_categories)
gold_errors = all_rows[gold_error_mask].copy()  # DataFrame nur Gold-Fehler

# Für jede Zeile: wie viele Modelle haben hier einen Fehler erkannt?
err_masks_gold = {
    m: gold_errors[m].astype(str).str.strip().str.lower().isin(error_categories)
    for m in model_cols
}
err_df_gold = pd.DataFrame(err_masks_gold)

# Anzahl Modelle mit Fehler je Gold-Fehler
gold_errors["Anz Modelle meldet Fehler"] = err_df_gold.sum(axis=1)

# Wie oft mind. 3 Modelle einig?
count_gold_3plus = (gold_errors["Anz Modelle meldet Fehler"] >= 3).sum()
recall_gold_3plus = round(count_gold_3plus / len(gold_errors) * 100, 1)

print(f"\nGold-Fehler, bei denen ≥3 Modelle Fehler gemeldet haben: {count_gold_3plus} von {len(gold_errors)} ({recall_gold_3plus} %)")

# Tabellarische Übersicht, welche Modelle je Fehler erkannt haben:
tab = gold_errors[[desc_col, "Musterlösung"] + model_cols + ["Anz Modelle meldet Fehler"]]
tab = tab.sort_values("Anz Modelle meldet Fehler", ascending=False)

# -----------------------------------------------


print("\nTabelle der Gold-Fehler (sortiert nach Modell-Konsens):")
print(tab.to_string(index=False))

print("\n=== False Positives pro Modell ===")
print(fp_df.to_string(index=False))

print("\n=== Fehler-Erkennung (nur Gold-Fehler) ===")
print(error_detection_df.to_string(index=False))

print("\n=== Gesamt (alle Tabellen) ===")
print(overall_stats.to_string(index=False))

print("\n=== Nur _flowchart-Tabellen ===")
print(flow_stats.to_string(index=False))

print("\n=== Nur Nicht-Flowchart-Tabellen ===")
print(nonflow_stats.to_string(index=False))
