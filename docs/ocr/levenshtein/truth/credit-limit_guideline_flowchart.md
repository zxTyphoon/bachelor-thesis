# Order to Cash – Credit Limit Guideline (Flowchart)

## Purpose
Festlegung globaler und einheitlicher Richtlinien zur Vergabe, Überwachung, Anpassung und periodischen Überprüfung von Kundenkreditlimits.

## Scope
Gilt für alle Geschäftseinheiten, Vertriebsorganisationen und Business Groups (BGs).

## Definitions
- **Credit Limit (CL):** Höchstbetrag offener Forderungen je Kunde.
- **Blocked Order:** Auftrag, dessen Wert das eingeräumte CL überschreitet, wird automatisch gesperrt.
- **Credit Committee:** Gremium, das Kreditlimitanträge > 1 Mio € prüft und genehmigt.
- **4-Augen-Prinzip:** Kritische Entscheidungen, insbesondere Genehmigungen und Änderungen von Kreditlimits, müssen von mindestens zwei unterschiedlichen autorisierten Personen geprüft und bestätigt werden.

## Version Control
| Version | Datum       | Änderungen                  | Autor         | Genehmigt von     |
|---------|-------------|-----------------------------|---------------|-------------------|
| 1.0     | 01.07.2024  | Erstversion                 | S. Mustermann | A. Beispiel      |
| 1.1     | 28.07.2025  | Klarstellung Prüfkriterien  | S. Mustermann | B. Prüfer        |

## Responsibilities
| Rolle            | Aufgabe                                                                                     |
|------------------|--------------------------------------------------------------------------------------------|
| Credit Mgmt      | Berechnet, prüft und genehmigt Kreditlimits, führt Monitoring durch, sorgt für jährliche Überprüfung. |
| Sales            | Stellt Forecast-Daten bereit, initiiert CL-Anträge.                                        |
| Controlling      | Überwacht DSO-KPI, prüft Einhaltung der Richtlinie.                                        |
| Credit Committee | Prüft und genehmigt Anträge > 1 Mio €.  

## Procedure

Die folgende Grafik beschreibt den vollständigen Prozess von Antragstellung, Genehmigung, Absicherung, Änderung und regelmäßiger Überprüfung des Kreditlimits:

```mermaid
flowchart TD
    A[CL-Antrag durch Vertrieb, Fiori-App] --> B[Scoring und Prüfung durch Credit Management; Dun & Bradstreet Rating und interne Kriterien]
    B --> C{Beantragter Betrag über 1 Mio €?}
    C -- Nein --> D[Genehmigung durch Credit Management; 4-Augen-Prinzip]
    C -- Ja --> E[Genehmigung durch Credit Committee; mind. 2 Mitglieder; 4-Augen-Prinzip]
    D --> F[Kritikalität und Sicherheiten prüfen]
    E --> F
    F --> G{Kreditsicherheit notwendig?}
    G -- Ja --> H[Kreditsicherheit einholen: z.B. Kreditversicherung, Bankgarantie, Standby Letter of Credit, Corporate/Personal Guarantee, Deposit]
    G -- Nein --> I[Keine Kreditsicherheit notwendig]
    H --> J[CL-Freigabe im System]
    I --> J
    J --> K[Mitteilung an Mitarbeitende per E-Mail/Intranet]
    J --> L[Dokumentation und Versionierung]
    K --> M[Regelmäßige Überprüfung jährlich durch Credit Management; 4-Augen-Prinzip]
    J --> N{CL überschritten?}
    N -- Ja --> O[Auftrag automatisch blockiert; Prüfung/Anpassung, Änderung nach gleichem Prozess]
    N -- Nein --> P[Normaler Ablauf]
```

## Kreditsicherheiten (Credit Securities)
- Eine Kreditabsicherung ist einzuholen, wenn das interne Scoring als kritisch eingestuft wird oder der beantragte Betrag > 1 Mio € beträgt.
- Zulässige Sicherheiten: Kreditversicherung, Bankgarantie, Standby Letter of Credit, Corporate Guarantee, Personal Guarantee, Deposit.
- Entscheidung erfolgt durch das Credit Management in Abstimmung mit dem Controlling.

## Compliance mit BG-Regeln
- Diese Guideline ist mit bestehenden BG-spezifischen Regelwerken abgestimmt.

## Review & Sign-off
- Diese Richtlinie wird mindestens einmal jährlich überprüft und aktualisiert.
- Alle Änderungen werden dokumentiert und von autorisierten Personen freigegeben (siehe Version Control).