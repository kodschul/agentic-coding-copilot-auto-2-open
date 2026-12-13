# Review: User Management

Referenzbericht des Agenten `reviewer` zum Change `add-user-management`, geprüft gegen die Szenarien der Spec.

| Befund | Datei | Schwere | Erledigt |
| --- | --- | --- | --- |
| Falsche Anmeldungen sind nicht begrenzt. | `focuslist/auth.py` | mittel | nein: steht als Risiko in `design.md`, vor einem Betrieb im Internet ergänzen |
| `tools/measure.py` misst ohne Anmeldung nur noch die Login-Seite. | `tools/measure.py` | niedrig | nein: bei der nächsten Messung anpassen |

**Ohne Befund:** Passwort nur als Hash, gleiche Meldung bei falschem Namen und Passwort, alle Routen gesperrt bis auf `auth.PUBLIC`, Rolle wird bei jeder Anfrage geprüft, letzter Admin geschützt, jedes Szenario der Spec hat einen Test.

**Fazit:** freigeben für Staging.
