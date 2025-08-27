import easyocr
from pdf2image import convert_from_path
import os
import numpy as np

# --- Configuration ---
poppler_path = r'C:\poppler-24.08.0\Library\bin'
input_dirs = [
    r'docs//pdf/normal',
    r'docs//pdf/faulty'
]
output_dir = r'docs//ocr/results_easyocr'
filetype = '.txt'

os.makedirs(output_dir, exist_ok=True)

reader = easyocr.Reader(['de', 'en'], gpu=False)

for input_dir in input_dirs:
    for filename in os.listdir(input_dir):
        if filename.lower().endswith('.pdf'):
            input_path = os.path.join(input_dir, filename)
            output_filename = os.path.splitext(filename)[0] + filetype
            output_path = os.path.join(output_dir, output_filename)

            print(f"OCR für {input_path} ...")
            # PDF to images
            images = convert_from_path(input_path, poppler_path=poppler_path)
            full_text = ""
            for i, img in enumerate(images):
                # EasyOCR expects file path or numpy array; PIL image works directly
                result = reader.readtext(np.array(img), detail=0, paragraph=True)
                text = result
                full_text += f"\n\n--- Seite {i+1} ---\n\n{text}"

            # Write output file (UTF-8)
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(full_text)

            print(f"Ergebnis gespeichert: {output_path}")

print("Alle PDFs verarbeitet.")
