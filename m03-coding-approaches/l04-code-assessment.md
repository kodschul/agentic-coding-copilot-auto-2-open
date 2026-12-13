# Lab 3.4: Mängel im Prototyp v0

**Leitfragen:**

<details>
<summary>Was sieht man im Browser nicht, was im Code steckt?</summary>

Ob Eingaben geprüft werden, ob es Tests gibt, ob Passwörter im Code stehen und ob dieselbe Logik zweimal existiert. Der Browser zeigt nur den Normalfall.

</details>

<details>
<summary>Welcher Mangel wäre in Produktion am teuersten?</summary>

Meist eine Sicherheitslücke, weil Angreifer sie ausnutzen können. Danach Fehler, die Daten still verfälschen, etwa doppelt vergebene Nummern.

</details>

- v0 läuft und sieht gut aus. Der Code hat trotzdem acht Mängel.
- Jeder Mangel bekommt einen Baustein. Die Liste ist der Fahrplan für alle weiteren Module.

## Begriffe

| Begriff | Bedeutung |
| --- | --- |
| XSS (Cross-Site Scripting) | eine Eingabe wird im Browser als Programm ausgeführt statt als Text angezeigt |
| Escaping | Zeichen wie `<` so umwandeln, dass der Browser sie nur anzeigt |
| Validierung | Eingaben prüfen, bevor sie gespeichert werden |

## Script als Aufgabentitel

Wird in v0 ein Titel mit einem `<script>`-Teil angelegt, führt der Browser ihn aus. Ein präparierter Link reicht dafür ebenfalls.

![FocusList v0 nach dem Anlegen eines Titels mit Skript: Über der Überschrift steht ein rotes Feld mit dem Text „Dieses rote Feld stammt aus dem Aufgabentitel“, erzeugt vom eingeschleusten Skript](../assets/images/m03/v0-xss.png)
_Quelle: eigener Screenshot, FocusList v0, 13.12.2026._

Die Ursache ist ein einziges Wort im Template. Jinja2 schützt Ausgaben automatisch, `|safe` schaltet den Schutz ab:

```html
Aufgabe „{{ request.args.get('created')|safe }}“ angelegt.
```

## Weitere Funde im Code von v0

Die neue Nummer zählt die Liste. Nach dem Löschen einer Aufgabe entstehen doppelte Nummern:

```python
task = {"id": len(tasks) + 1, "title": title, "priority": priority, "done": False}
```

Der Filter steht zweimal im Code, jedes Mal anders. Deshalb liefert `/api/tasks?status=all` nur die offenen Aufgaben:

```python
want_done = request.args["status"] == "done"
tasks = [t for t in tasks if t["done"] is want_done]
```

## Status-quo-Liste

Die acht Mängel von v0, geordnet nach Schaden in Produktion:

| # | Mangel | Stelle | Baustein | Modul |
| --- | --- | --- | --- | --- |
| 1 | Titel läuft als Programm (XSS) | `index.html` | Regel für Templates, Skill `security-checker` | 4, 6 |
| 2 | leerer Titel und beliebige Priorität werden gespeichert | `__init__.py` | Skill `test-writer` für die API, `security-checker` für das Formular | 5, 6 |
| 3 | fester Schlüssel `"dev"` und Debug-Modus im Code | `__init__.py`, `run.py` | Scanner und `security-checker` | 6 |
| 4 | doppelte Nummern nach dem Löschen | `store.py` | Projektregeln | 4 |
| 5 | Logik verstreut, Filter doppelt | `__init__.py` | Projektregeln, Umbau in Schichten | 4 |
| 6 | keine Tests für neue Funktionen, niemand prüft unabhängig | `tests/` | Skill `test-writer`, Agent `reviewer`, Hook | 5, 7, 8 |
| 7 | feste Breiten, auf dem Handy abgeschnitten | `index.html` | Agent mit Browser | 8 |
| 8 | jeder sieht und ändert alles, keine Anmeldung | ganze App | Spec und Agenten-Team | 10 |

Ab hier arbeitet der Kurs agentisch: Jedes Modul baut einen Baustein ein und hakt Zeilen ab.

## Fazit

- Im Browser lief v0. Die Mängel stecken in Annahmen, Struktur, Tests und Sicherheit.
- Nicht der Agent ist schlecht, ihm fehlten Regeln und Prüfungen.
