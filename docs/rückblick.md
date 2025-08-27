## Code Optimierung

**Truth-Bereinigungscode wurde optimiert:**

- **Bullet-Hyphen Handling:**  
  - Vorher: Alle `-` wurden global entfernt → führte dazu, dass zusammengesetzte Wörter wie *Non-PO* zu *NonPO* wurden.  
  - Nachher: Nur Bullet-Hyphen am **Zeilenanfang** (`- `) werden entfernt.  
  - Ergebnis: Deutlich geringere künstliche Levenshtein-Distanz.

- **Mermaid-Blöcke:**  
  - Vorher: Mit Restsyntax (A[Text], B{Decision}) im Output.  
  - Nachher:  
    1. Nur **sichtbarer Text** aus `[ ]` und `{ }` wird übernommen.  
    2. **IDs/Buchstaben** und **Klammern** werden entfernt.  
  - Ergebnis: Flowchart-Texte sind in Clean-Truth enthalten → fairer OCR-Vergleich, aber ohne störende Mermaid-Syntax.

- **Weitere Cleaning-Optimierungen:**  
  - Markdown-Symbole `* _ #` und Tabellen-Trenner werden entfernt.  
  - Whitespace normalisiert → alle Whitespaces zu einem Leerzeichen.  
  - Eckige und geschweifte Klammern entfernt → verhindert Überreste von Mermaid-Knoten.

**Effekt auf Metriken (EasyOCR / Tesseract):**
- **Durchschnittliche Levenshtein-Distanz** sank um ca. **12–13 %**.  
- **Maximalfehler** verringerten sich stark (EasyOCR: –249, Tesseract: –285).  
- **CER** sank konsistent → bessere Vergleichbarkeit der OCR-Engines.  
- Größter Effekt bei Dokumenten mit **Flowcharts**.