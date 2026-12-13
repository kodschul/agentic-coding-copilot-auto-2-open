# Review: Aufgabe bearbeiten

Referenzbericht des Agenten `reviewer`, gestartet von `feature-lead`. Runde 1 fand die ersten zwei Befunde, die Spalte „Erledigt“ zeigt den Stand danach.

| Befund | Datei | Schwere | Erledigt |
| --- | --- | --- | --- |
| Speichern setzte `done` auf `false`. Eine erledigte Aufgabe war nach dem Bearbeiten wieder offen. | `focuslist/routes.py:58` | hoch | ja: nur `title` und `priority` ändern, Test ergänzt |
| Speichern mit unbekannter ID lieferte 400 statt 404. | `focuslist/routes.py:50` | mittel | ja: Aufgabe zuerst laden, Test ergänzt |
| Das Eingabefeld ist mit `w-96` (384 Pixel) breiter als ein Handy-Bildschirm. | `focuslist/templates/edit.html:16`, `index.html:18` | mittel | nein: betrifft auch die Startseite, eigener Schritt |
| Die deutschen Namen der Prioritäten stehen in zwei Templates. | `focuslist/templates/edit.html:2`, `index.html:2` | niedrig | nein: bei der nächsten Änderung zusammenlegen |

**Ohne Befund:** Schichten, Prüfung mit `tasks.validate()`, Escaping, Redirect nach POST, Tests mit Normal-, Grenz- und Fehlerfall.

**Fazit:** nach Korrektur freigeben.
