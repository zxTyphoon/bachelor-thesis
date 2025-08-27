```mermaid
flowchart TD
    A[Reiseantrag einreichen] --> B[Pre-Approval durch Line Manager]
    B --> C{Kosten und Limits eingehalten}
    C -- Ja --> D[Buchung über SAP Concur oder Travel Agency]
    C -- Nein --> E[Genehmigung durch VP erforderlich]
    E --> D
    D --> F[Reise antreten]
    F --> G[Spesenbericht und Belege einreichen]
    G --> H[Prüfung Finance und Manager Vier-Augen-Prinzip]
    H --> I[Erstattung]
```