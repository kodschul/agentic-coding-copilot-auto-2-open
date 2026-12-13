# Cheatsheet Modul 2: GitHub Copilot einrichten und steuern

Stand: 12/2026

## FocusList starten

| Schritt | Befehl |
| --- | --- |
| Umgebung anlegen | `python3 -m venv .venv` (Windows: `python -m venv .venv`) |
| Umgebung aktivieren | `source .venv/bin/activate` (Windows: `.venv\Scripts\Activate.ps1`) |
| Pakete | `python -m pip install -r requirements.txt` und `npm install` |
| CSS bauen | `npm run build:css` |
| App starten | `flask --app focuslist run --debug`, Adresse <http://127.0.0.1:5000> |
| anderer Port | `--port 5001` anhängen |
| Tests | `python -m pytest` |

## Tasten

| Aktion | Windows, Linux | macOS |
| --- | --- | --- |
| Vorschlag annehmen | Tab | Tab |
| nächstes Wort annehmen | Ctrl+→ | Cmd+→ |
| ablehnen | Esc | Esc |
| nächste Alternative | Alt+] | Option+] |
| Chat öffnen (VS Code) | Ctrl+Alt+I | Ctrl+Cmd+I |
| Befehlspalette (VS Code) | Ctrl+Shift+P | Cmd+Shift+P |

## Modi

| Modus | Ändert Dateien | Einsatz |
| --- | --- | --- |
| Ask | nein | verstehen |
| Plan | nein | Schritte und offene Fragen festlegen |
| Agent | ja, Befehle nach Freigabe | umsetzen |

## Kontrolle

| Was | Wie |
| --- | --- |
| Befehl prüfen | Freigabe lesen; einmalig oder für die Sitzung erlauben |
| Änderung verwerfen | Undo an Abschnitt, Datei oder Runde |
| Anfrage zurücknehmen | „Restore Checkpoint“ |
| vor Keep | Dateien passend? Neue Pakete? Tests grün? |

## Alte Anleitung, heutiger Weg

| Alt (Local-Harness) | Copilot-Harness |
| --- | --- |
| `/explain` | Frage in Ask, Datei anhängen |
| `/fix`, `/tests` | Auftrag an Agent |
| `#file` | „Add Context“ |
| `.github/prompts/` | Skill |

## VS Code und JetBrains

| Baustein | VS Code | JetBrains |
| --- | --- | --- |
| Agent-Modus, Checkpoints, MCP | ja | ja |
| Instructions, Skills, Custom Agents | ja | Vorschau |
| Hooks | Vorschau | nein |

Quelle: [Copilot customization cheat sheet](https://docs.github.com/en/copilot/reference/customization-cheat-sheet), abgerufen am 13.12.2026.
