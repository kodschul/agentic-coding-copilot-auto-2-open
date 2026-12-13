# Akzeptanzkriterien: User Management

Grundlage für den Change `add-user-management`. Jede Zeile wird ein Szenario in der Spec und später ein Test.

## Teil 1: Anmelden

| Nr. | WHEN | THEN |
| --- | --- | --- |
| 1 | Name und Passwort stimmen, Konto ist aktiv | Aufgabenliste erscheint, Name steht im Kopf |
| 2 | Name unbekannt oder Passwort falsch | in beiden Fällen 401 und „Name oder Passwort ist falsch.“ |
| 3 | Seite ohne Anmeldung öffnen | Weiterleitung zu `/login` |
| 4 | `/api/tasks` ohne Anmeldung aufrufen | 401 |
| 5 | „Abmelden“ anklicken | nächster Aufruf führt zu `/login` |
| 6 | Benutzer anlegen | `data/users.json` enthält nur den Hash, nie das Passwort |

## Teil 2: Verwalten

| Nr. | WHEN | THEN |
| --- | --- | --- |
| 7 | `member` öffnet `/users` | 403 |
| 8 | `admin` legt einen Benutzer mit freiem Namen an | Benutzer steht in der Liste und kann sich anmelden |
| 9 | Name vergeben oder Passwort kürzer als 10 Zeichen | 400 mit Meldung, niemand wird angelegt |
| 10 | `admin` deaktiviert ein Konto | dieser Benutzer verliert sofort den Zugriff |
| 11 | letzter aktiver Admin soll deaktiviert oder herabgestuft werden | abgelehnt, nichts ändert sich |

## Vorgaben

- Rollen: `admin` und `member`. Alle Benutzer sehen dieselbe Aufgabenliste.
- Passwort-Hash mit `generate_password_hash()` und `check_password_hash()` aus Werkzeug, keine neuen Pakete.
- Alle Seiten sind gesperrt, Ausnahmen stehen in einer Liste an einer Stelle.
- Erster Admin: `flask --app focuslist create-user anna --role admin`.

## Nicht im Umfang

Registrierung durch Besucher, Passwort vergessen, eigene Aufgabenlisten pro Benutzer.
