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