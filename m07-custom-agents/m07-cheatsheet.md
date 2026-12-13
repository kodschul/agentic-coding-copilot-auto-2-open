# Cheatsheet Modul 7: Custom Agents und Deploy

Stand: 12/2026

## Agent-Datei

| Teil | Regel |
| --- | --- |
| Ort | `.github/agents/<name>.agent.md` |
| `name` | Name in der Auswahl und beim Aufruf als Subagent |
| `description` | was der Agent tut, wann er passt, was er nicht ändert |
| `tools` | so wenig wie möglich |
| `model` | optional, eigenes Modell |
| Text | Rolle, Ablauf, Grenzen, Berichtsform |

## Werkzeuge

| Name | Erlaubt |
| --- | --- |
| `read`, `search` | lesen, suchen |
| `edit` | ändern |
| `execute` | Terminal |
| `agent` | Subagents starten |
| `todo`, `web` | Aufgabenliste, Webseiten |

## Rollen der FocusList

| Agent | `tools` | Einsatz |
| --- | --- | --- |
| `feature-lead` | `read, search, edit, execute, agent, todo` | neues Feature |
| `tester` | `read, search, edit, execute` | Tests, nur `tests/` |
| `reviewer` | `read, search` | Prüfung |
| `release` | `read, search, execute` | Auslieferung |

## Guter Auftrag an einen Subagent

1. Zweck des Features
2. betroffene Dateien
3. Akzeptanzkriterien
4. Form des Ergebnisses

## Deploy

| Befehl | Wirkung |
| --- | --- |
| `python tools/deploy.py staging` | Backup, Deploy, Kontrolle |
| <http://127.0.0.1:5050> | Staging im Browser |
| `deployments.csv` | Protokoll aller Auslieferungen |
| `$HOME/kurs/staging/app.log` | Meldungen der Staging-App |
