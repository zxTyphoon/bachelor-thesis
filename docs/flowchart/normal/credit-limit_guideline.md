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