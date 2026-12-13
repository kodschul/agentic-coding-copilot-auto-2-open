# FocusList – Regeln für Agenten

Web-App für Aufgaben mit Priorität.

## Stack

Python 3.12+, Flask 3, Jinja2, Tailwind CSS v4, Daten in `data/tasks.json`, Tests mit pytest.

## Schichten

- `focuslist/__init__.py`: nur `create_app()`, Konfiguration, Blueprints registrieren
- `focuslist/routes.py`: Controller für Webseiten. Eingabe lesen, Service aufrufen, Antwort liefern
- `focuslist/api.py`: Controller für die JSON-API, Vertrag in `docs/api.md`
- `focuslist/auth.py`: Anmeldung. Schützt alle Seiten und die API
- `focuslist/admin.py`: Controller für `/users`, nur Rolle `admin`
- `focuslist/users.py`: Service für Benutzer, Rollen und Passwörter
- `focuslist/tasks.py`: Service. Fachlogik und Regeln
- `focuslist/store.py`: Repository. Nur hier werden die JSON-Dateien gelesen und geschrieben

Aufrufe gehen immer in dieser Richtung: Controller → Service → Repository.

## Befehle

- Start: `flask --app focuslist run --debug`
- Tests: `python -m pytest` (vor jeder Übergabe, alle grün)
- Quality Gate: `python tools/gate.py` (Tests, Coverage ab 90 %, Scan). Läuft als Hook nach jeder Runde.
- E2E-Test: `python -m pytest e2e`
- Pipeline: `.github/workflows/ci.yml` nutzt dasselbe Gate. Prüfungen nur in `tools/gate.py` ändern.
- CSS: `npm run build:css` nach neuen Tailwind-Klassen

## Agenten

- `feature-lead` baut Features und startet `tester` und `reviewer`.
- `release` liefert auf Staging aus, nur mit Freigabe und nur über `tools/deploy.py`.

## Konventionen

- Eingaben immer im Server mit `tasks.validate()` prüfen, im Formular und in der API.
- Listen im Browser seitenweise mit `tasks.paginate()` anzeigen.
- Neue ID immer über `tasks.next_id()`, nie `len(tasks) + 1`.
- Nach einem POST-Formular immer Redirect mit `url_for`, Hinweise mit `flash()`.
- Unbekannte ID: 404. Regelverstoß in der API: 400 mit `{"errors": [...]}`.
- Jede neue Route ist ohne Anmeldung gesperrt. Ausnahmen stehen nur in `auth.PUBLIC`.
- Große Features beginnen als Change in `openspec/changes/`, der Plan ist dessen `tasks.md`.
- Jede neue Route bekommt Tests: Normalfall und Fehlerfall.
- Layout zuerst für das Handy (`w-full`), ab `sm:` nebeneinander.
- Oberfläche auf Deutsch, Code und Bezeichner auf Englisch.

## Verbote

- Keine neuen Pakete ohne Rückfrage.
- Keine Passwörter oder Schlüssel im Code, `.env` nicht lesen, kein `debug=True`.
- Kein `|safe` in Templates.
- Passwörter nie speichern, ausgeben oder protokollieren, nur den Hash speichern.
- `data/tasks.json` und `data/users.json` nicht in Tests verändern.
