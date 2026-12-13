# Performance der Aufgabenliste

Gemessen mit `python tools/measure.py` und 20.000 Beispielaufgaben aus `python tools/seed_tasks.py`. Werte vom Referenzrechner, 13.12.2026.

| Messung | Antwortzeit (Median) | Größe der Seite |
| --- | --- | --- |
| vorher (v2, alle Aufgaben auf einer Seite) | 450 ms | 14.879 KB |
| nachher (v3, 50 Aufgaben pro Seite) | 39 ms | 39 KB |

**Ursache:** `index.html` erzeugt für jede der 20.000 Aufgaben einen Listeneintrag mit zwei Formularen. Das Lesen der JSON-Datei macht nur einen kleinen Teil aus.

**Änderung:** `tasks.paginate()` liefert 50 Aufgaben pro Seite.

**Grenze:** Die JSON-Datei wird weiter bei jedem Aufruf komplett gelesen. Ab etwa 100.000 Aufgaben lohnt sich eine Datenbank.
