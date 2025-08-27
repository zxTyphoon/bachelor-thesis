import os
import Levenshtein
import numpy as np

# Ordnerpfade
truth_dir = r'docs\ocr\levenshtein\clean_truth'
ocr_dirs = {
    'easyocr': r'docs\ocr\levenshtein\clean_ocr\easyocr',
    'tesseract': r'docs\ocr\levenshtein\clean_ocr\tesseract'
}
output_files = {
    'easyocr': r'docs\ocr\levenshtein\results_easyocr.txt',
    'tesseract': r'docs\ocr\levenshtein\results_tesseract.txt'
}

# Hole alle .txt-Dateinamen aus Truth (sortiert, damit Zuordnung stimmt)
truth_files = sorted([f for f in os.listdir(truth_dir) if f.endswith('.txt')])

def compare_and_write(ocr_name):
    ocr_dir = ocr_dirs[ocr_name]
    result_lines = []
    distances = []
    rel_distances = []

    for fname in truth_files:
        truth_path = os.path.join(truth_dir, fname)
        ocr_path = os.path.join(ocr_dir, fname)

        if not os.path.exists(ocr_path):
            print(f"Warnung: {ocr_name} Output für {fname} nicht gefunden, übersprungen!")
            continue

        with open(truth_path, 'r', encoding='utf-8') as f:
            truth_text = f.read()
        with open(ocr_path, 'r', encoding='utf-8') as f:
            ocr_text = f.read()

        # Levenshtein-Distanz (absolut)
        dist = Levenshtein.distance(truth_text, ocr_text)
        # Relative Distanz (an Länge des Truth-Textes)
        rel_dist = dist / max(len(truth_text), 1)

        distances.append(dist)
        rel_distances.append(rel_dist)

        result_lines.append(
            f"{fname}: Levenshtein = {dist}, rel. Levenshtein = {rel_dist:.4f}, Truth-Länge = {len(truth_text)}, OCR-Länge = {len(ocr_text)}"
        )

    # Statistiken
    if distances:
        avg = np.mean(distances)
        med = np.median(distances)
        minv = np.min(distances)
        maxv = np.max(distances)
        avg_rel = np.mean(rel_distances)
        med_rel = np.median(rel_distances)
        min_rel = np.min(rel_distances)
        max_rel = np.max(rel_distances)
    else:
        avg = med = minv = maxv = avg_rel = med_rel = min_rel = max_rel = 0

    # Zusammenfassen
    result_lines.append("\n--- Statistiken (absolute Distanz) ---")
    result_lines.append(f"Durchschnitt: {avg:.2f}")
    result_lines.append(f"Median:       {med:.2f}")
    result_lines.append(f"Min:          {minv:.2f}")
    result_lines.append(f"Max:          {maxv:.2f}")
    result_lines.append("\n--- Statistiken (relative Distanz, bezogen auf Truth-Länge) ---")
    result_lines.append(f"Durchschnitt: {avg_rel:.4f}")
    result_lines.append(f"Median:       {med_rel:.4f}")
    result_lines.append(f"Min:          {min_rel:.4f}")
    result_lines.append(f"Max:          {max_rel:.4f}")

    # Speichern
    with open(output_files[ocr_name], 'w', encoding='utf-8') as f:
        for line in result_lines:
            f.write(line + '\n')

    print(f"Ergebnisse für {ocr_name} in {output_files[ocr_name]} gespeichert.")

# Für beide OCR-Engines durchführen
for ocr in ocr_dirs.keys():
    compare_and_write(ocr)