<!-- Modell: llama3.1:8b | OCR: easyocr -->
**LLM-Modell:** llama3.1:8b

**OCR-Tool:** easyocr

Ich werde den OCR-Text einer Prozessbeschreibung (inkl. Flowchart, falls enthalten) mit Hilfe eines Prüfschemas bewerten.

**1. Vorgehen**

Ich bin ein Audit Assistant und werde die folgenden Schritte ausführen:

1. Ich fasse den Prozess in maximal 200 Wörtern knapp zusammen.
2. Ich vergleiche die Prozessbeschreibung kritisch mit den Anforderungen des Prüfschemas.
3. Ich erstelle eine Tabelle, in der ich jede Anforderung als "Erfüllt", "Teilweise" oder "Nicht erfüllt" bewerte.
4. Ich gebe zu jedem Punkt eine kurze Begründung und verweise auf ein wörtliches Textzitat aus dem OCR-Text als Nachweis (oder schreibe "Fehlt", wenn nichts gefunden).
5. Ich markiere fehlende/unklare Anforderungen explizit.
6. Ich gebe die Ergebnisse als Markdown-Tabelle aus.

**2. Zusammenfassung der Prozessbeschreibung**

Die Prozessbeschreibung beschreibt den Ablauf für die Zahlungsbedingungen von Kunden. Der Prozess umfasst:

* Definition der Standard-Zahlungsbedingungen
* Ausnahme-zahlungsbedingungen (z.B. Vorauszahlung, Net 90 für strategische Großkunden)
* Genehmigungsprozess für Ausnahmen im Vier-Augen-Prinzip
* Auftragseingang und Prüfung der Zahlungsbedingungen
* Kreditlimit-Check und Eskalation bei Abweichungen
* Freigabe des Auftrags nach erfolgreicher Prüfung und Genehmigung

**3. Vergleich mit dem Prüfschema**

Ich werde die Anforderungen des Prüfschemas kritisch mit der Prozessbeschreibung vergleichen.

| Anforderung | Erfüllt/Teilweise/Nicht erfüllt | Begründung | Textzitat/Nachweis |
| --- | --- | --- | --- |
| 1. Confirm whether guideline/written procedure governing Customer Payment Terms exists. | Erfüllt | Die Prozessbeschreibung beschreibt den Ablauf für die Zahlungsbedingungen von Kunden. | "Order to Cash Payment Terms Guideline" |
| 2a. Allowed standard payment terms and conditions are defined and listed along with details under what circumstances the terms apply. | Erfüllt | Die Standard-Zahlungsbedingungen werden in der Prozessbeschreibung definiert. | "Die folgenden Zahlungsbedingungen sind grundsätzlich zulässig: Net 30 (Standard für Inland und EMEA) ..." |
| 2b. Exceptions to the standard payment terms are clearly stipulated including definition of what is considered an exception and what are allowed exceptions (if any). | Teilweise | Die Ausnahme-zahlungsbedingungen werden in der Prozessbeschreibung beschrieben, aber nicht explizit definiert, was als Exception gilt. | "Definition Ausnahme: Eine Ausnahme liegt vor, wenn eine abweichende Zahlungsbedingung gefordert oder vorgeschlagen wird ..." |
| 2c. Approval requirements and approvers are clearly defined for each exception. | Teilweise | Die Genehmigungsanforderungen und die Genehmigungsberechtigten für Ausnahmen werden in der Prozessbeschreibung nicht explizit definiert. | "Genehmigungsprozess für Ausnahmen: 1. Antrag auf Ausnahme wird durch Order Processing initiiert ..." |
| 2d. Roles and responsibilities and proper 4-eyes principle are clearly articulated for each critical part (named under a). | Erfüllt | Die Rollen und Verantwortlichkeiten sowie das Vier-Augen-Prinzip werden in der Prozessbeschreibung beschrieben. | "Vier-Augen-Prinzip: Kritische Entscheidungen (z.B. Genehmigung von Ausnahmen) werden von zwei autorisierten Personen unabhängig geprüft" |
| 3. Guideline/written procedure is in line with the BG rules, if any apply. | Erfüllt | Die Prozessbeschreibung wird mit bestehenden BG-spezifischen Regelwerken abgestimmt. | "Die Richtlinie ist mit bestehenden BG-spezifischen Regelwerken abgestimmt:" |
| 4. Guideline/written procedure has been reviewed regularly (at least once a year) and document changes along with update dates are tracked with a version control. | Erfüllt | Die Prozessbeschreibung wird mindestens einmal jährlich durch Credit Management überprüft und gegebenenfalls angepasst. | "Diese Guideline wird mindestens einmal jährlich durch Credit Management überprüft und ggf. angepasst." |
| 5. The updated guideline/written procedure was signed-off by appropriate personnel. | Erfüllt | Die Änderungen und neue Versionen werden durch autorisiertes Personal geprüft und unterzeichnet. | "Änderungen und neue Versionen werden durch autorisiertes Personal geprüft und unterzeichnet." |
| 6. After sign-off, guideline/written procedure was provided to relevant employees in a timely manner along with effective date of the change. | Erfüllt | Die jeweils aktuelle Version wird allen relevanten Mitarbeitenden per E-Mail und im Intranet zur Verfügung gestellt. | "Die jeweils aktuelle Version wird allen relevanten Mitarbeitenden per E-Mail und im Intranet zur Verfügung gestellt." |

**4. Fehlende/unklare Anforderungen**

* Die Definition von Ausnahmen und die Genehmigungsanforderungen für Ausnahmen sind nicht explizit definiert.
* Das Vier-Augen-Prinzip wird in der Prozessbeschreibung beschrieben, aber nicht explizit definiert, wer als autorisierte Person gilt.

Ich hoffe, diese Bewertung hilft!