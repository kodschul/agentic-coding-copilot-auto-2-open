# Lab 11.1: Rückblick und Transfer

**Leitfragen:**

<details>
<summary>Was würde im eigenen Team den größten Unterschied machen?</summary>

Für viele Teams eine kurze `AGENTS.md`: Befehle, Aufbau, Verbote. Sie kostet eine Stunde und wirkt bei jeder Anfrage. Wer schon Regeln hat, gewinnt mit einem automatischen Gate am meisten.

</details>

<details>
<summary>Welche Aufgabe gibt man als Erstes ganz an einen Agenten ab?</summary>

Eine kleine, gut prüfbare: Tests für vorhandenen Code ergänzen, Pakete aktualisieren oder einen Fehler mit klarer Beschreibung beheben.

</details>

- FocusList ist fertig: Anmeldung, Rollen, REST-API, automatische Prüfungen, Auslieferung auf Staging.
- Jeder Baustein hat einen Mangel des ersten Prototyps behoben.
- Im eigenen Projekt genügt für den Anfang ein Baustein.

## FocusList von v0 bis v7

```mermaid
flowchart LR
    V0["v0<br/>Prototyp"] --> V1["v1<br/>Instructions"]
    V1 --> V2["v2<br/>Skill,<br/>REST-API"]
    V2 --> V3["v3<br/>Security,<br/>Tempo"]
    V3 --> V4["v4<br/>Agenten-Team,<br/>Staging"]
    V4 --> V5["v5<br/>Hooks,<br/>Browser"]
    V5 --> V6["v6<br/>Pipeline,<br/>DORA"]
    V6 --> V7["v7<br/>Spec,<br/>Anmeldung"]
```

![FocusList v0 im Browser: Formular, Filter und Aufgabenliste des Prototyps](../assets/images/m03/v0-browser.png)
_Quelle: eigener Screenshot, FocusList v0, 13.12.2026._

![FocusList v7 im Browser: Kopfzeile mit dem Link „Benutzer“, dem Namen anna und „Abmelden“; darunter Formular, Filter und drei Aufgaben mit „Bearbeiten“ und „Löschen“](../assets/images/m10/v7-browser.png)
_Quelle: eigener Screenshot, FocusList v7, 13.12.2026._

Von außen kommen Anmeldung, Bearbeiten und Löschen dazu. Der größere Unterschied ist unsichtbar: 93 Tests, ein Quality Gate und eine Auslieferung mit Freigabe.

## Status-quo-Liste gegen v7

| Nr. | Mangel in v0 | Behoben durch | Modul |
| --- | --- | --- | --- |
| 1 | Titel läuft als Programm (XSS) | Regel für Templates, `security-checker` | 4, 6 |
| 2 | leerer Titel, beliebige Priorität | REST-API mit Validierung, `security-checker` | 5, 6 |
| 3 | fester Schlüssel, Debug-Modus im Code | `bandit`, `security-checker` | 6 |
| 4 | doppelte Nummern | `AGENTS.md` | 4 |
| 5 | Logik verstreut | Umbau in Schichten | 4 |
| 6 | keine Tests, niemand prüft unabhängig | `test-writer`, `reviewer`, Hook `checks` | 5, 7, 8 |
| 7 | auf dem Handy abgeschnitten | Agent mit Browser, E2E-Test | 8 |
| 8 | keine Anmeldung | Spec und Agenten-Team | 10 |

Weiter offen und bewusst so: Anmeldeversuche sind nicht begrenzt, und die App läuft ohne HTTPS. Beides gehört vor einen Betrieb im Internet.

## Passender Baustein je Problem

| Beobachtung im Alltag | Baustein |
| --- | --- |
| dieselbe Korrektur in jedem Chat | Instructions |
| dieselbe Aufgabe läuft jedes Mal anders ab | Skill |
| der Agent prüft sich selbst und findet nichts | Custom Agent |
| „bitte nicht“ hat schon einmal nicht gereicht | Hook |
| der Agent sieht etwas nicht, z. B. den Browser | MCP |
| großes Feature mit offenen Fragen | Spec |

## Einstieg im eigenen Projekt

| Schritt | Inhalt | Fertig, wenn |
| --- | --- | --- |
| 1. `AGENTS.md` | Befehle, Aufbau, Verbote, höchstens 40 Zeilen | der Agent nennt in einer neuen Sitzung den richtigen Testbefehl |
| 2. ein Skill | die häufigste wiederkehrende Aufgabe, oft Tests schreiben | der Skill greift ohne direkten Aufruf |
| 3. ein Gate | ein Befehl für Tests und Scan | derselbe Befehl läuft lokal und in der Pipeline |

Weitere Bausteine erst, wenn ein Problem sie verlangt.

| Gate in | Tests und Coverage | Sicherheits-Scan | Pakete |
| --- | --- | --- | --- |
| Python | `pytest --cov` | `bandit` | `pip-audit` |
| Java | JUnit, JaCoCo | SpotBugs mit Find Security Bugs | OWASP Dependency-Check |
| C# | `dotnet test`, Coverlet | .NET-Analyzer, Regelgruppe Security | `dotnet list package --vulnerable` |

Instructions, Skills und Agenten bleiben in jeder Sprache gleich aufgebaut. Nur die Befehle darin ändern sich.

## Copilot außerhalb des Editors

Stand: 13.12.2026. Dieselben Dateien aus dem Repo wirken auch dort:

| Ort | Einsatz |
| --- | --- |
| Copilot Cloud Agent | Aufgabe auf GitHub zuweisen, Ergebnis kommt als Pull Request |
| Copilot CLI | Agent im Terminal |

![GitHub-Dialog „Assign Copilot to issue“ mit Feld für einen Zusatz-Prompt, Auswahl von Repository, Branch und Custom Agent und dem Button „Assign“](https://docs.github.com/assets/cb-103529/images/help/copilot/cloud-agent/assign-to-copilot-dialog.png)
_Quelle: GitHub Docs, Using Copilot cloud agent on GitHub (https://docs.github.com/en/copilot/how-tos/use-copilot-agents/cloud-agent/use-cloud-agent-on-github), GitHub, CC BY 4.0, abgerufen am 07.11.2026._

![Copilot CLI im Terminal: Begrüßung und die Frage, ob dem Ordner vertraut wird](https://docs.github.com/assets/cb-213582/images/help/copilot/copilot-cli-welcome.png)
_Quelle: GitHub Docs, About GitHub Copilot CLI (https://docs.github.com/en/copilot/concepts/copilot-surfaces/copilot-cli), GitHub, CC BY 4.0, abgerufen am 07.11.2026._

| Weiterlesen | Wofür |
| --- | --- |
| [Customization (VS Code)](https://code.visualstudio.com/docs/agent-customization/overview) | alle Bausteine in der Doku |
| [OWASP Top 10:2025](https://owasp.org/Top10/2025/0x00_2025-Introduction/) | Sicherheitsrisiken |
| [DORA-Metriken](https://dora.dev/guides/dora-metrics/) | Auslieferung messen |
| [OpenSpec](https://github.com/Fission-AI/OpenSpec) | Specs im Repo |

## Fazit

- Der Agent ist so gut wie das, was im Repo steht.
- Acht Mängel, acht Antworten: Regeln, Abläufe, Rollen, Prüfungen, Specs.
- Anfang im eigenen Projekt: `AGENTS.md`, ein Skill, ein Gate.
