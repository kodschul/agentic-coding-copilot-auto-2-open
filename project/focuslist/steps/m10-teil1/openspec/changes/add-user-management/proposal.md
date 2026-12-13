## Why

Wer die Adresse der FocusList kennt, sieht und ändert alle Aufgaben. Dieser Punkt ist im Sicherheitsbericht offen (A01 Broken Access Control). Bevor die App außerhalb des eigenen Rechners läuft, braucht sie eine Anmeldung.

## What Changes

- Anmelden mit Name und Passwort, Abmelden, alle Seiten und die API nur noch mit Anmeldung.
- Zwei Rollen: `member` arbeitet mit Aufgaben, `admin` verwaltet zusätzlich Benutzer.
- Seite „Benutzer“ für Admins: anlegen, Rolle ändern, deaktivieren und aktivieren.
- Befehl `flask create-user` für den ersten Admin.
- **BREAKING:** `/api/tasks` antwortet ohne Anmeldung mit 401.

Nicht im Umfang: Registrierung durch Besucher, Passwort vergessen, eigene Aufgabenlisten pro Benutzer.

## Capabilities

### New Capabilities

- `user-management`: Anmeldung, Rollen und Verwaltung der Benutzer.

### Modified Capabilities

- keine

## Impact

- Neu: `focuslist/auth.py`, `focuslist/users.py`, `focuslist/admin.py`, `login.html`, `users.html`, `data/users.json` (nicht im Repo)
- Geändert: `focuslist/__init__.py`, `focuslist/store.py`, `base.html`, `tools/client.py`, `tools/dast_probe.py`, Tests
- Keine neuen Pakete: Werkzeug ist mit Flask installiert.
