import os
import re

# Eingabe- und Ausgabeordner
input_folder  = r'docs\ocr\levenshtein\truth'
output_folder = r'docs\ocr\levenshtein\clean_truth'
os.makedirs(output_folder, exist_ok=True)

def md_to_plaintext(md_text: str) -> str:
    lines = md_text.split('\n')
    cleaned = []

    in_mermaid = False
    in_code   = False

    for line in lines:
        stripped = line.strip()

        # Mermaid-Fence öffnen?
        if stripped.startswith('```mermaid'):
            in_mermaid = True
            continue
        # Mermaid-Fence schließen?
        if in_mermaid and stripped.startswith('```'):
            in_mermaid = False
            continue

        if in_mermaid:
            # Aus jeder Zeile die Texte in [...] oder {...} extrahieren
            nodes    = re.findall(r'\[([^\]]+)\]', line)
            choices  = re.findall(r'\{([^}]+)\}',  line)
            all_text = nodes + choices
            if all_text:
                # Füge als eine Zeile zusammen, Trennzeichen Leerzeichen
                cleaned.append(' '.join(all_text))
            continue

        # allgemeiner Codeblock (nicht mermaid) toggeln
        if stripped.startswith('```'):
            in_code = not in_code
            continue
        if in_code:
            cleaned.append(line)
            continue

        # Tabellen: Trenner überspringen, Pipes entfernen
        if '|' in line:
            if re.match(r'^\s*\|?\s*-[-\s|]*\|?\s*$', line):
                continue
            cleaned.append(line.replace('|', ' '))
            continue

        # Überschriften: '#' entfernen
        if stripped.startswith('#'):
            cleaned.append(stripped.lstrip('#').strip())
            continue

        # Bullet-Hyphen nur am Zeilenanfang entfernen
        line = re.sub(r'^\s*-\s+', '', line)

        cleaned.append(line)

    text = '\n'.join(cleaned)

    # Markdown-Reste entfernen (außer Bindestriche)
    text = re.sub(r'[*_`>#]', '', text)
    # Klammern entfernen
    text = re.sub(r'[\[\]\{\}]', '', text)
    # Whitespace normalisieren
    text = re.sub(r'\s+', ' ', text)

    return text.strip()

# Verarbeite alle .md-Dateien
for fname in os.listdir(input_folder):
    if not fname.lower().endswith('.md'):
        continue
    inp = os.path.join(input_folder, fname)
    out = os.path.join(output_folder, fname[:-3] + '.txt')

    with open(inp,  'r', encoding='utf-8') as f:
        md = f.read()
    with open(out, 'w', encoding='utf-8') as f:
        f.write(md_to_plaintext(md))

    print(f"Konvertiert: {fname} → {os.path.basename(out)}")

print("Alle Dateien wurden bereinigt und gespeichert.")
