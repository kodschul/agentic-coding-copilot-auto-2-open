# Sicherheitsbericht FocusList

Referenzbericht zu Stand v2, erstellt mit `/security-checker`. Die Spalte „Status“ zeigt den Stand nach der Korrektur (v3).

| Befund | OWASP | Datei | Schwere | Status |
| --- | --- | --- | --- | --- |
| Der Text aus `?created=` kommt mit `\|safe` ungeprüft ins HTML. Ein Link mit `<script>` führt fremdes JavaScript aus. | A05 Injection | `focuslist/templates/index.html:15` | hoch | behoben: Hinweis mit `flash()` |
| Der Schlüssel `secret_key` steht im Code. Wer ihn kennt, kann Sitzungs-Cookies fälschen. | A04 Cryptographic Failures | `focuslist/__init__.py:13` | hoch | behoben: Wert aus `FOCUSLIST_SECRET` |
| `debug=True` im Code. Der Debugger kann im Browser Code ausführen. | A02 Security Misconfiguration | `run.py:6` | hoch | behoben: `run.py` entfernt |
| Das Formular prüft Titel und Priorität nicht. Leere und beliebig lange Titel werden gespeichert. | A06 Insecure Design | `focuslist/routes.py:22`, `:23` | mittel | behoben: `tasks.validate()` wie in der API |
| Ein unbekannter Filter wird stillschweigend angenommen. | A06 Insecure Design | `focuslist/routes.py:15` | niedrig | behoben: nur erlaubte Werte |
| Keine Anmeldung: Wer die Adresse kennt, sieht und ändert alle Aufgaben. | A01 Broken Access Control | `focuslist/routes.py` | niedrig, solange die App nur lokal läuft | behoben in v7: Anmeldung, Rollen |
| Beliebig viele falsche Anmeldungen sind möglich. Ein Programm kann Passwörter durchprobieren. | A07 Authentication Failures | `focuslist/auth.py` | mittel | offen: vor einem Betrieb im Internet begrenzen |

**Ohne Befund:** unbekannte IDs liefern 404, die API prüft Eingaben, keine Dateipfade aus Eingaben, `.env` steht in `.gitignore`.
