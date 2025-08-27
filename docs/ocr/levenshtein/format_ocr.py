import os
import re

def normalize_text(text):
    lines = text.split('\n')
    cleaned_lines = []
    for line in lines:
        if re.match(r'^\s*-{2,}\s*(seite|page)\s*\d+\s*-{2,}\s*$', line, flags=re.IGNORECASE):
            continue
        cleaned_lines.append(line)
    cleaned_text = '\n'.join(cleaned_lines)
    # Normalisiere: Kleinbuchstaben, alle Whitespaces zu einem Space
    cleaned_text = cleaned_text.lower()
    cleaned_text = re.sub(r'\s+', ' ', cleaned_text)
    return cleaned_text.strip()

# Quell- und Zielordner
folder_pairs = [
    (r'docs\ocr\results_tesseract', r'docs\ocr\levenshtein\clean_ocr\tesseract'),
    (r'docs\ocr\results_easyocr',   r'docs\ocr\levenshtein\clean_ocr\easyocr')
]

for input_folder, output_folder in folder_pairs:
    os.makedirs(output_folder, exist_ok=True)
    for filename in os.listdir(input_folder):
        if filename.endswith('.txt'):
            input_path = os.path.join(input_folder, filename)
            output_path = os.path.join(output_folder, filename)
            with open(input_path, 'r', encoding='utf-8') as f:
                content = f.read()
            normed = normalize_text(content)
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(normed)
            print(f"Bereinigt: {input_path} -> {output_path}")

print("Alle OCR-Resultate wurden bereinigt und gespeichert.")
