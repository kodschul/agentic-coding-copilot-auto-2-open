# Lab 1.2: KI-Werkzeuge und sechs Bausteine

**Leitfragen:**

<details>
<summary>Was muss ein neues Teammitglied immer wissen, was nur manchmal?</summary>

Immer: Sprache, Aufbau des Projekts, Startbefehl, Verbote. Nur manchmal: die Anleitung für eine bestimmte Aufgabe, etwa „so schreiben wir Tests“. Genauso wird das Wissen für einen Agenten aufgeteilt.

</details>

<details>
<summary>Was soll ein Agent nie dürfen, egal wie man ihn bittet?</summary>

Zum Beispiel Passwortdateien lesen oder ganze Ordner löschen. Solche Grenzen dürfen nicht nur eine Bitte sein, sie müssen technisch gelten.

</details>

- Agenten arbeiten an drei Orten: im Editor, im Terminal, in der Cloud.
- Sechs Bausteine lenken einen Agenten. Jeder beantwortet genau eine Frage.
- Der Kurs baut sie nacheinander in dasselbe Projekt ein.

## Begriffe

| Begriff | Bedeutung |
| --- | --- |
| IDE | Entwicklungsumgebung mit Editor, z. B. VS Code, IntelliJ oder PyCharm |
| CLI | Programm für die Kommandozeile, läuft im Terminal |
| Repo (Repository) | Ordner mit dem Code und allen Dateien eines Projekts |
| Pull Request | Vorschlag, geänderten Code zu übernehmen, mit Prüfung durch andere |

## KI-Werkzeuge nach Ort

| Ort | Beispiele (Stand: 11/2026) | Typischer Einsatz |
| --- | --- | --- |
| IDE | GitHub Copilot, Cursor, JetBrains AI | tägliche Arbeit, jede Änderung sofort sichtbar |
| Terminal | Claude Code, Codex CLI, Copilot CLI | Agent im Projektordner, auch auf Servern |
| Cloud | Copilot Cloud Agent, Codex Cloud | lange Aufgaben, Ergebnis als Pull Request |

![Cursor-Agentenfenster: links Liste der Agent-Sitzungen, in der Mitte Auftrag und Zusammenfassung, rechts die geänderten Dateien](https://cursor.com/docs-static/images/agent/homepage-hero.png)
_Quelle: Cursor Docs (https://cursor.com/docs), © Anysphere (Cursor), Hersteller-Screenshot (extern verlinkt), abgerufen am 07.11.2026._

![OpenAI Codex CLI im Terminal: Auf die Bitte „Explain this code base to me“ erstellt der Agent einen Plan und erkundet das Projekt](https://raw.githubusercontent.com/openai/codex/main/.github/codex-cli-splash.png)
_Quelle: GitHub, openai/codex (https://github.com/openai/codex), OpenAI, Apache-2.0, abgerufen am 07.11.2026._

Oben ein Agent im Editor, unten einer im Terminal. Der Ablauf ist gleich: Auftrag, Plan, Änderung, Prüfung. Der Kurs nutzt GitHub Copilot in VS Code.

## Sechs Bausteine für Agenten

| Baustein | Frage | In einfachen Worten | Modul |
| --- | --- | --- | --- |
| Instructions | Was muss der Agent immer wissen? | Projektregeln, die bei jeder Anfrage mitgehen | 4 |
| Skill | Wie geht eine wiederkehrende Aufgabe? | Anleitung, die nur bei Bedarf geladen wird | 5, 6 |
| Custom Agent | Wer darf was? | eigene Rolle mit begrenzten Werkzeugen | 7 |
| Hook | Was muss immer passieren, was nie? | eigenes Skript, das automatisch läuft und blockieren kann | 8 |
| MCP | Welche Werkzeuge fehlen dem Agenten? | Anschluss für zusätzliche Werkzeuge, z. B. einen Browser | 8 |
| Spec | Was genau soll entstehen? | schriftlich vereinbartes Verhalten, bevor Code entsteht | 10 |

Jeder Baustein greift an einer Stelle des Agenten-Loops aus Lab 1.1 ein:

```mermaid
flowchart LR
    I["Instructions"] --> P["Planen"]
    SP["Spec"] --> P
    SK["Skill"] --> P
    P --> W["Werkzeug nutzen"]
    CA["Custom Agent"] --> W
    M["MCP"] --> W
    HK["Hook"] --> W
    W --> C["Ergebnis prüfen"]
    HK --> C
    C -- "nicht fertig" --> P
```

## Welches Problem welcher Baustein löst

| Problem | Baustein |
| --- | --- |
| „Der Agent nutzt `unittest`, obwohl das Team `pytest` verwendet.“ | Instructions |
| „Jede Sicherheitsprüfung läuft anders ab.“ | Skill |
| „Der Agent prüft seinen eigenen Code und findet nie etwas.“ | Custom Agent |
| „Der Agent vergisst, die Tests laufen zu lassen.“ | Hook |
| „Der Agent sieht nicht, wie die Seite im Browser aussieht.“ | MCP |
| „Unter ‚Benutzerverwaltung‘ versteht jede Person etwas anderes.“ | Spec |

## Gleiche Bausteine in Copilot, Claude Code und Codex

Stand: 11/2026. Quellen: [Agent harnesses](https://code.visualstudio.com/docs/agents/run/agent-harnesses), [Migrate customizations](https://code.visualstudio.com/docs/agent-customization/migrate-customizations)

| Baustein | GitHub Copilot | Claude Code | OpenAI Codex |
| --- | --- | --- | --- |
| Instructions | `AGENTS.md` | `CLAUDE.md` | `AGENTS.md` |
| Skills | `.github/skills/` | `.claude/skills/` | `.agents/skills/` |
| Custom Agents | `.github/agents/` | `.claude/agents/` | eigene Konfiguration |

Wer das Werkzeug wechselt, nimmt die Ideen mit und ändert vor allem Ordnernamen. Auch die Programmiersprache spielt keine Rolle: Dieselben Dateien funktionieren in Java- und C#-Projekten.

## Fahrplan der zwei Tage

Alle Übungen bauen an einer App weiter, der FocusList. Sie ist am Ende eine getestete und abgesicherte Web-App mit Anmeldung.

| Stand | Modul | Neu in der FocusList |
| --- | --- | --- |
| `start` | 2 | Liste mit Zähler |
| v0 | 3 | anlegen, erledigen, filtern (schnell gebaut, ungeprüft) |
| v1 | 4 | Projektregeln, aufgeräumter Code, löschen |
| v2 | 5 | Tests und vollständige Schnittstelle für andere Programme |
| v3 | 6 | Sicherheitslücken geschlossen, schnelle Seiten |
| v4 | 7 | bearbeiten, gebaut und ausgeliefert von einem Agenten-Team |
| v5 | 8 | automatische Prüfungen, Test im Browser |
| v6 | 9 | dieselben Prüfungen auf GitHub, Kennzahlen zur Auslieferung |
| v7 | 10 | Anmeldung, Rollen, Benutzerverwaltung |

![FocusList v7 im Browser: Kopfzeile mit angemeldetem Benutzer und Link „Benutzer“, darunter Formular, Filter und Aufgabenliste](../assets/images/m10/v7-browser.png)
_Quelle: eigener Screenshot, FocusList v7, 13.12.2026._

So sieht das Ergebnis am Ende von Tag 2 aus.

## Fazit

- Ort und Baustein sind zwei getrennte Fragen.
- Sechs Bausteine, sechs Fragen: immer wissen, wiederkehrend erledigen, wer darf was, erzwingen, zusätzliche Werkzeuge, was genau.
- Der Agent ist so gut wie das, was im Repo steht.
