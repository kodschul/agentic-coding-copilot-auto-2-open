# Lab 2.4: Freigaben, Keep/Undo, Checkpoints und Verantwortung

**Leitfragen:**

<details>
<summary>Welche Befehle soll niemand ungefragt im eigenen Terminal ausführen?</summary>

Alles, was löscht (`rm -rf`), installiert, veröffentlicht oder Zugangsdaten liest. Solche Befehle nur nach eigener Prüfung freigeben.

</details>

<details>
<summary>Wer haftet, wenn KI-Code ein Datenleck verursacht?</summary>

Nicht die KI. Verantwortlich ist, wer den Code übernimmt und ausliefert: das Team und das Unternehmen.

</details>

- Vor jedem Befehl fragt der Agent um Freigabe. Das ist die wichtigste Kontrollstelle.
- Jede Änderung lässt sich behalten (Keep) oder verwerfen (Undo).
- Wer KI-Code übernimmt, verantwortet ihn.

## Begriffe

| Begriff | Bedeutung |
| --- | --- |
| Freigabe | Bestätigung, bevor der Agent ein Werkzeug oder einen Befehl ausführt |
| Diff | Vergleich von altem und neuem Stand einer Datei |
| Checkpoint | gespeicherter Stand der Dateien vor einer Anfrage im Chat |
| Autopilot | Agent erteilt sich Freigaben selbst und arbeitet ohne Rückfrage |
| Secret | Passwort, API-Schlüssel oder Token; gehört nie in Code oder Chat |

## Kontrollstellen im Agenten-Loop

```mermaid
flowchart LR
    Z["Ziel und Grenzen"] --> P["Planen"]
    P --> W["Werkzeug nutzen"]
    W -. "Freigabe?" .-> F["Mensch: erlauben<br/>oder ablehnen"]
    F -.-> W
    W --> C["Ergebnis prüfen"]
    C -- "nicht fertig" --> P
    C -- "fertig" --> D["Mensch: Diff lesen<br/>Keep oder Undo"]
```

## Freigaben für Befehle

| Befehl des Agenten | Entscheidung |
| --- | --- |
| `python -m pytest` | erlauben, ändert nichts |
| `npm run build:css` | erlauben, erzeugt nur die CSS-Datei |
| `pip install <paket>` | nur nach Prüfung von Name und Zweck |
| `rm -rf …`, `cat .env` | ablehnen |

![Freigabe-Anfrage im Chat mit den Schaltflächen „Allow“ und „Skip“; das Menü bietet „Allow in this Session“, „Allow in this Workspace“ und „Always Allow“](https://code.visualstudio.com/assets/docs/agents/approvals/chat-approve-tool.png)
_Quelle: VS Code Docs, „Manage approvals and permissions“ (https://code.visualstudio.com/docs/agents/run/approvals), Microsoft, CC BY 3.0 US, abgerufen am 07.11.2026._

Im Kurs gilt: einmalig oder für die Sitzung erlauben, nie „Always Allow“. Der Autopilot bleibt aus, bis Tests und automatische Prüfungen den Agenten absichern.

## Keep, Undo und Checkpoints

| Was | Wie |
| --- | --- |
| einzelne Stelle verwerfen | Undo direkt am Abschnitt im Editor |
| eine Datei verwerfen | Undo in der Liste der geänderten Dateien |
| eine ganze Anfrage zurücknehmen | „Restore Checkpoint“ über der Anfrage im Chat |

![VS Code mit Agent-Änderungen: neuer Testabschnitt grün hinterlegt, mit „Keep“ und „Undo“; im Chat rechts die Liste „2 files changed“ und eine Freigabe-Anfrage für „npm test“](https://code.visualstudio.com/assets/blogs/2025/02/24/agent-mode.webp)
_Quelle: VS Code Blog, „Introducing GitHub Copilot agent mode (preview)“ (https://code.visualstudio.com/blogs/2025/02/24/introducing-copilot-agent-mode), Microsoft, CC BY 3.0 US, abgerufen am 07.11.2026._

Ansicht 2025; die Beschriftungen können heute leicht abweichen.

![Chat-Verlauf: Über einer früheren Anfrage erscheint die Schaltfläche „Restore Checkpoint“](https://code.visualstudio.com/assets/docs/agents/chat-checkpoints/chat-restore-checkpoint.png)
_Quelle: VS Code Docs, „Review and revert agent changes“ (https://code.visualstudio.com/docs/agents/run/review-code-edits), Microsoft, CC BY 3.0 US, abgerufen am 07.11.2026._

Ein Checkpoint setzt nur Änderungen aus dem Chat zurück. Was ein Terminal-Befehl gelöscht hat, bringt er nicht sicher zurück.

Drei Fragen vor jedem Keep:

1. Gehören alle geänderten Dateien zum Auftrag?
2. Sind neue Pakete dazugekommen?
3. Sind die Tests noch grün?

## Verantwortung, Datenschutz und Lizenzen

| Thema | Risiko | Umgang |
| --- | --- | --- |
| Verantwortung | niemand hat den Code gelesen | gleiche Regeln wie für Code aus dem Team: Review und Tests |
| Datenschutz | Kundendaten im Prompt verlassen das Firmennetz | nur erfundene oder anonymisierte Beispiele |
| Secrets | Schlüssel im Chat | vorher ersetzen; ein kopierter Schlüssel wird sofort gesperrt |
| Lizenz | Vorschlag gleicht fremdem Code | Copilot-Filter für öffentlichen Code in der Organisation prüfen |
| Pakete | Agent nennt ein Paket, das es nicht gibt oder das falsch geschrieben ist | Name und Herkunft vor der Installation prüfen |

Einzelheiten hängen von Vertrag, Land und Branche ab; dieses Handout ist keine Rechtsberatung.

## Fazit

- Freigabe, Diff und Checkpoint sind die drei Kontrollstellen im Chat.
- Löschende Befehle nie ungeprüft freigeben.
- Nichts übernehmen, was nicht verstanden und getestet ist.
