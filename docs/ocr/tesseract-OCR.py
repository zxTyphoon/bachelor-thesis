import pytesseract
from pdf2image import convert_from_path
import os

# Konfiguration
tesseract_path = r'C:\Program Files\Tesseract-OCR\tesseract.exe'
poppler_path = r'C:\poppler-24.08.0\Library\bin'
input_dirs = [
    r'docs\pdf\normal',
    r'docs\pdf\faulty'
]
output_dir = r'docs\ocr\results_tesseract'
filetype = '.txt'

pytesseract.pytesseract.tesseract_cmd = tesseract_path
os.makedirs(output_dir, exist_ok=True)

for input_dir in input_dirs:
    for filename in os.listdir(input_dir):
        if filename.lower().endswith('.pdf'):
            input_path = os.path.join(input_dir, filename)
            output_filename = os.path.splitext(filename)[0] + filetype
            output_path = os.path.join(output_dir, output_filename)

            print(f"OCR für {input_path} ...")
            # PDF in Bilder umwandeln
            images = convert_from_path(input_path, poppler_path=poppler_path)
            full_text = ""
            for i, img in enumerate(images):
                text = pytesseract.image_to_string(img, lang='deu')
                full_text += f"\n\n--- Seite {i+1} ---\n\n{text}"

            # Datei schreiben (UTF-8)
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(full_text)

            print(f"Ergebnis gespeichert: {output_path}")

print("Alle PDFs verarbeitet.")
