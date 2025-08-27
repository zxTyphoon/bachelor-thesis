# Evaluation of LLM-based OCR and Document Analysis Tools for Auditing Documents

Dieses Repository enthält die Materialien, Skripte und Dokumentationen zur Bachelorarbeit  
**„Evaluation LLM-basierter OCR- und Dokumentanalyse-Tools zur Verarbeitung von Dokumenten im Audit-Umfeld“**  
von Sean Tyler Straub, DHBW Mannheim, 2025.

---

## Repository Structure

- [master.pdf](master.pdf) – Die vollständige Bachelorarbeit im PDF-Format

- [docs/](docs/) – Alle Dokumente und Skripte für diese Arbeit
- [docs/excel/](docs/excel/) – Tabellen mit Tool-Antworten und Code der Matrizen
- [docs/excel/png/](docs/excel/png/) – PNG-Diagramme der Matrizen
- [docs/flowchart/](docs/flowchart/) – Flowcharts in Markdown (Mermaid) und PNG
- [docs/llm/](docs/llm/) – Code für LLM-Calls über Ollama, Ergebnisse und Zeitmessungen
- [docs/md/](docs/md/) – Testdokumente im Markdown-Format (Prozessbeschreibungen, normal und faulty)
- [docs/ocr/](docs/ocr/) – Code und Ergebnisse der OCR-Analyse
- [docs/ocr/levenshtein/](docs/ocr/levenshtein/) – Bereinigung von Ground Truth und OCR-Ergebnissen, Berechnung der Levenshtein-Distanzen
- [docs/pdf/](docs/pdf/) – Testdokumente im PDF-Format (Prozessbeschreibungen, normal und faulty)

- [img/](img/) – Sonstige Bilder und Grafiken der Arbeit
- [textpages/](textpages/) – LaTeX-Seiten der Bachelorarbeit

---

## Abstract (DE)

Diese Arbeit untersucht den Einsatz von Large Language Models (LLMs) in Kombination mit Optical Character Recognition (OCR) zur automatisierten Verarbeitung von Auditing-Dokumenten. Ziel ist die Evaluation aktueller kommerzieller Enterprise-Lösungen und leistungsfähiger Open-Source-Modelle unter realitätsnahen Audit-Bedingungen.

Als Anwendungsfall dient die Analyse und Bewertung von Prozessbeschreibungen. Hierfür wurden Dokumente mit und ohne Flowchart-Anteile erstellt, per OCR erfasst und anhand einheitlicher Prüfschemata von verschiedenen LLM-basierten Systemen ausgewertet.

Die Evaluation kombiniert quantitative Kennzahlen wie die Character Error Rate (CER) und die Levenshtein-Distanz zur Messung der OCR-Genauigkeit mit einer qualitativen Analyse der Modellantworten. Berücksichtigt werden dabei Konsistenz, Vollständigkeit, Fehlerrobustheit und semantische Korrektheit.

Die Ergebnisse zeigen, dass moderne Open-Source-Modelle in bestimmten Szenarien eine Genauigkeit von bis zu 92,7 % erreichen und damit mit kommerziellen Lösungen vergleichbar sind. Enterprise-Systeme bieten jedoch derzeit Vorteile bei Stabilität und Integrationstiefe. Die Arbeit schließt mit einer Diskussion methodischer Einschränkungen und einem Ausblick auf Optimierungspotenziale, insbesondere durch leistungsfähigere Hardware, multimodale Modelle und eine Kosten-Nutzen-Betrachtung im Audit-Umfeld.

---

## Abstract (EN)

This thesis investigates the use of Large Language Models (LLMs) in combination with Optical Character Recognition (OCR) for the automated processing of auditing documents. The objective is to evaluate state-of-the-art commercial enterprise solutions as well as powerful open-source models under realistic audit conditions.

The use case focuses on the analysis and evaluation of process descriptions. Documents with and without flowcharts were created, processed via OCR, and analyzed by various LLM-based systems using standardized evaluation criteria.

The evaluation combines quantitative metrics such as Character Error Rate (CER) and Levenshtein distance to measure OCR accuracy with a qualitative analysis of model responses. Criteria include consistency, completeness, error tolerance, and semantic correctness.

Results show that modern open-source models can achieve up to 92.7% accuracy in certain scenarios, making them comparable to commercial solutions. However, enterprise systems currently provide advantages in stability and integration. The thesis concludes with a discussion of methodological limitations and potential optimizations, particularly through more powerful hardware, multimodal models, and cost-benefit analyses in the auditing domain.

---

## Author

**Sean Tyler Straub**  
Bachelor of Science in Business Informatics (Software Engineering), DHBW Mannheim, 2025  
Freudenberg Corporate IT  

GitHub: [@zxTyphoon](https://github.com/zxTyphoon)  
LinkedIn: [Sean Tyler Straub](https://www.linkedin.com/in/sean-tyler-straub/)  

---

## License

This thesis is licensed under the [Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International (CC BY-NC-SA 4.0)](LICENSE) license.

You are welcome to cite or reference this work for educational and research purposes.  
Commercial use, reproduction of large parts, or redistribution without permission is not allowed.  
If you adapt or build upon this work, your contributions must be shared under the same license.