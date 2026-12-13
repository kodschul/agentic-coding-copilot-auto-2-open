# Projektdateien: FocusList

FocusList ist eine Web-App für Aufgaben und das Projekt für alle Übungen. Sie wächst vom Startprojekt bis v7.

| | |
| --- | --- |
| Server | Flask 3 mit Jinja2-Templates |
| Aussehen | Tailwind CSS v4 |
| Daten | JSON-Dateien in `data/` |
| Tests | `pytest`, ab v5 zusätzlich im Browser |
| Adresse | <http://127.0.0.1:5000>, Staging <http://127.0.0.1:5050> |

## Stände und Module

| Stand | Entsteht in | Neu | Dateien |
| --- | --- | --- | --- |
| start | – | Liste aus `data/tasks.json`, ein Test | `focuslist/start/` |
| – | Modul 2 | Zähler, `.vscode/` | `steps/m02/` |
| v0 | Modul 3 | Prototyp mit Mängeln, `tools/client.py` | `steps/m03/` |
| v1 | Modul 4 | `AGENTS.md`, Schichten, Löschen | `steps/m04/` |
| v2 | Modul 5 | `test-writer`, REST-API, Java- und PowerShell-Tests | `steps/m05/` |
| v3 | Modul 6 | `security-checker`, Validierung, Seiten | `steps/m06/` |
| v4 | Modul 7 | vier Agenten, Bearbeiten, Staging | `steps/m07/` |
| v5 | Modul 8 | Hooks, `gate.py`, Browser-Test | `steps/m08/` |
| v6 | Modul 9 | `ci.yml`, `dora.py` | `steps/m09/` |
| v7 | Modul 10 | Anmeldung, Rollen, Benutzerseite | `steps/m10-teil1/`, `steps/m10-teil2/` |

Ein Ordner in `steps/` enthält nur Dateien, die in diesem Modul neu sind oder sich ändern. Gelöschte Dateien stehen in `_entfernt.txt`.

## Einen Stand herstellen

Ausführung im Ordner der Kursunterlagen (Windows: `python`):

```bash
python3 project/focuslist/catch_up.py <modul> <neuer-ordner>
```

| Aufruf | Ergebnis |
| --- | --- |
| `… m02 $HOME/kurs/focuslist` | Startprojekt |
| `… m04 $HOME/kurs/focuslist-m04` | v0, Beginn von Modul 4 |
| `… m06 $HOME/kurs/focuslist-m06` | v2, Beginn von Tag 2 |
| `… m10 $HOME/kurs/focuslist-m10` | v6, Beginn von Modul 10 |
| `… m10-teil2 $HOME/kurs/focuslist-teil2` | Anmeldung fertig, Verwaltung fehlt |
| `… final $HOME/kurs/focuslist-final` | fertige App v7 |

Der Zielordner muss leer oder neu sein. Danach „Start“ in der `README.md` des neuen Ordners folgen und dort weiterarbeiten.

## Vorlagen für die Übungen

Einige Übungen beginnen mit Dateien, in denen Lücken markiert sind (`LÜCKE`). Sie liegen in `vorlagen/` und landen mit einem Befehl im Projekt:

```bash
python3 project/focuslist/catch_up.py vorlagen m07 $HOME/kurs/focuslist
```

Vorhandene Dateien überschreibt das Skript nicht.
