# Purchasing Guideline (Flowchart)

## Purpose
Diese Richtlinie definiert die Mindestanforderungen für den gesamten Beschaffungsprozess von Waren und Dienstleistungen, einschließlich Pflicht zur Nutzung von Bestellanforderungen (Purchase Requisitions) und Bestellungen (Purchase Orders, POs), Ausnahmen, Genehmigungsregeln und Compliance-Anforderungen.

## Scope
Gilt für alle Geschäftseinheiten und Business Groups (BGs) der Freudenberg-Gruppe weltweit. Vorgaben sind mit der IFRS- und BG-Guideline abgestimmt.

## Definitions
- **Purchase Requisition (BANF):** Interne Bedarfsmeldung zur Einleitung des Beschaffungsprozesses
- **Purchase Order (PO):** Verbindliche Bestellung gegenüber dem Lieferanten
- **Non-PO Purchase:** Ausnahme, z.B. bei Notfällen, Einzelgenehmigung durch Bereichsleitung notwendig
- **3-Quote-Rule:** Vergleich von mindestens drei Angeboten bei Beschaffung ab 5 k €
- **4-Augen-Prinzip:** Jede PO sowie Änderungen daran müssen von zwei autorisierten Mitarbeitenden geprüft und freigegeben werden

## Version Control
| Version | Datum      | Änderungen                              | Autor         | Genehmigt von   |
|---------|------------|-----------------------------------------|---------------|-----------------|
| 1.0     | 01.07.2024 | Erstversion                             | S. Mustermann | A. Beispiel     |
| 1.1     | 29.07.2025 | Ergänzung Compliance und Non-PO Prozess | S. Mustermann | B. Prüfer       |

## Responsibilities
| Rolle              | Aufgabe                                                                                  |
|--------------------|-----------------------------------------------------------------------------------------|
| Bedarfsträger      | Erfassung des Bedarfs, ggf. Lieferantenvorschlag                                        |
| Buyer              | Erstellung von RFQs und POs, Angebotsvergleich, Compliance-Checks, Überwachung offener POs |
| Commodity Manager  | Vertragsverhandlung, Genehmigung ab 10 k €, Auswahl von Rahmenverträgen                 |
| Quality            | Lieferantenaudit, ESG-Bewertung                                                        |
| Bereichsleitung    | Genehmigung von Non-PO Käufen und von Ausnahmen     

## Procedure
Das nachfolgende Flowchart zeigt alle kritischen Schritte des Beschaffungsprozesses:

```mermaid
flowchart TD
    A[Bedarfsermittlung über Purchase Requisition / BANF im SAP SRM System] --> B{Non-PO-Fall?}
    
    %% Standardweg
    B -- Nein --> C[Sanktionslistenprüfung]
    C --> D[RFQ an mindestens drei Lieferanten; ab 5k Euro 3-Quote-Rule]
    D --> E[TCO-Angebotsvergleich durch Buyer; Rahmenverträge bevorzugt]
    E --> F[Konfliktprüfung durch Selbstdeklaration und System vor Bestellung]
    F --> G{ESG-Bewertung für kritische Lieferanten notwendig?}
    G -- Ja --> H[Lieferant macht ESG Self Assessment]
    G -- Nein --> I[ESG-Bewertung entfällt]
    H --> J[PO im System erstellen]
    I --> J
    J --> K[Freigabe nach Berechtigungsmatrix: Buyer bis 10k Euro, Commodity Manager ab 10k Euro]
    K --> L[Freigabe mit Vier-Augen-Prinzip; gilt auch für Änderungen]
    L --> M{STCs abweichend?}
    M -- Ja --> N[Abweichung begründen, Genehmigung durch Bereichsleitung]
    M -- Nein --> O[STCs Standard]
    N --> P[PO an Lieferanten senden]
    O --> P
    P --> Q[Monitoring offener Bestellungen monatlich]
    Q --> R{Verzögerung?}
    R -- Ja --> S[Ersatzlieferant identifizieren, Kunde informieren]
    R -- Nein --> T[Warenempfang, Abschluss]

    %% Non-PO-Prozess
    B -- Ja --> U[Begründung für Non-PO schriftlich dokumentieren]
    U --> V[Genehmigung durch Bereichsleitung nach Vier-Augen-Prinzip]
    V --> J

    %% Dokumentation und Compliance als eigene Knoten
    Q --> W[Alle Schritte und Freigaben im System dokumentieren]
    Q --> X[Richtlinie ist BG- und IFRS-konform]

    %% Review, Sign-off & Communication
    T --> Y[Richtlinie mindestens jährlich prüfen und ggf. aktualisieren]
    Y --> Z[Veröffentlichung im Intranet, Mitarbeitende per E-Mail informieren]
```