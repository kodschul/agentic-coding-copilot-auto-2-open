## Context

Die FocusList hat keine Anmeldung. Daten liegen in JSON-Dateien, gelesen und geschrieben nur in `store.py`.

## Goals / Non-Goals

**Goals:** Zugriff nur mit Anmeldung, zwei Rollen, Verwaltung im Browser.

**Non-Goals:** Registrierung, Passwort vergessen, Anmeldung über fremde Dienste.

## Decisions

- **Passwort nur als Hash** mit `generate_password_hash()` aus Werkzeug. Ein Hash lässt sich prüfen, aber nicht zurückrechnen. Keine eigene Verschlüsselung.
- **Sitzung als signiertes Cookie** von Flask. Im Cookie steht nur der Name; Rolle und Status werden bei jeder Anfrage frisch gelesen. Ein deaktivierter Benutzer ist sofort draußen.
- **Schutz an einer Stelle** (`before_app_request` in `auth.py`). Alles ist gesperrt, Ausnahmen stehen in einer Liste. Eine vergessene neue Route ist damit geschützt statt offen.
- **Dieselbe Fehlermeldung** bei falschem Namen und falschem Passwort. Sonst lässt sich herausfinden, welche Namen es gibt.
- **`SameSite=Lax` für das Cookie.** Fremde Seiten können keine Formulare mit der Sitzung absenden.
- **API mit HTTP Basic**, damit `tools/client.py` ohne Browser funktioniert.

## Risks / Trade-offs

- [Kein Limit für falsche Anmeldungen] → offen, vor einem Betrieb im Internet ergänzen.
- [Passwörter gehen ohne HTTPS im Klartext über das Netz] → nur lokal betreiben, im Internet nur mit HTTPS.
- [Admin sperrt sich aus] → der letzte aktive Admin kann weder deaktiviert noch herabgestuft werden.
