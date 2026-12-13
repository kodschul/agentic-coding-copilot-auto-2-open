# FocusList – Regeln für Agenten

Web-App für Aufgaben mit Priorität.

## Stack

LÜCKE: Sprache, Framework, CSS, Datenablage, Testwerkzeug (siehe README.md und requirements.txt)

## Schichten

- `focuslist/__init__.py`: nur `create_app()`, Konfiguration, Blueprints registrieren
- `focuslist/routes.py`: Controller. Eingabe lesen, Service aufrufen, Antwort liefern
- `focuslist/tasks.py`: Service. Fachlogik und Regeln
- `focuslist/store.py`: Repository. Nur hier wird die JSON-Datei gelesen und geschrieben

Aufrufe gehen immer in dieser Richtung: Controller → Service → Repository.

## Befehle

- Start: LÜCKE
- Tests: LÜCKE (vor jeder Übergabe, alle grün)
- CSS: `npm run build:css` nach neuen Tailwind-Klassen

## Konventionen

- Neue ID immer über `tasks.next_id()`, nie `len(tasks) + 1`.
- Nach einem POST-Formular immer Redirect mit `url_for`, Hinweise mit `flash()`.
- Unbekannte ID: 404.
- LÜCKE: Regel für Tests bei neuen Routen
- Oberfläche auf Deutsch, Code und Bezeichner auf Englisch.

## Verbote

- LÜCKE: neue Pakete
- LÜCKE: Passwörter, Schlüssel und `.env`
- `data/tasks.json` nicht in Tests verändern.
