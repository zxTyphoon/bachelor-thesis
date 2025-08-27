```mermaid
flowchart TD
    A[Auftragseingang] --> B{Standard-Zahlungsbedingung vorhanden?}
    B -- Nein --> C[Neue Bedingung anlegen]
    C --> D{Entspricht Standard?}
    D -- Nein --> E[Ausnahmeprozess starten]
    E --> F[Prüfung & Genehmigung durch Credit Mgmt – Vier-Augen]
    F --> G[Freigabe und Dokumentation]
    D -- Ja --> G
    B -- Ja --> H[Kreditlimit prüfen]
    H --> G
    G --> I[Auftrag freigeben]
```