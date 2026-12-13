# Lab 4.3: Architektur-Prompt und Änderungen über mehrere Dateien

**Leitfragen:**

<details>
<summary>Woran merkt man, dass eine Datei zu viel macht?</summary>

Daran, dass sich für jede Änderung dieselbe Datei ändert und man nicht in einem Satz sagen kann, wofür sie da ist.

</details>

<details>
<summary>Wie stellt man sicher, dass nach einem Umbau noch alles funktioniert?</summary>

Mit Tests, die vorher und nachher grün sind, und mit kleinen Schritten: erst umbauen, dann Neues ergänzen, nie beides zugleich.

</details>

- Ein Architektur-Prompt nennt Zielstruktur, Grenzen und „Verhalten bleibt gleich“.
- Erst ein Plan, dann der Umbau, dann das neue Feature.
- Ergebnis ist FocusList v1: drei Schichten und der Button „Löschen“.

## Begriffe

| Begriff | Bedeutung |
| --- | --- |
| Refactoring | Code umbauen, ohne dass sich sein Verhalten ändert |
| Architektur | Aufteilung des Codes und die Regel, wer wen aufrufen darf |
| Design Pattern | bewährte Lösung für ein wiederkehrendes Problem, mit einem Namen |
| Repository-Pattern | Design Pattern: genau eine Stelle kennt den Speicherort der Daten |
| Multi-File-Editing | ein Auftrag ändert mehrere zusammengehörige Dateien |

## Drei Schichten der FocusList

```mermaid
flowchart LR
    B["Browser"] --> R["routes.py<br/>Controller"]
    R --> T["tasks.py<br/>Service"]
    T --> S["store.py<br/>Repository"]
    S --> J["tasks.json"]
```

Wie im Restaurant: Die Bedienung nimmt die Bestellung auf, die Küche kocht, nur das Lager holt Zutaten aus dem Regal. Wird die JSON-Datei später durch eine Datenbank ersetzt, ändert sich nur `store.py`.

In Java heißen die Schichten üblicherweise `TaskController`, `TaskService` und `TaskRepository`, in C# genauso. Der Prompt unten funktioniert dort mit angepassten Dateinamen.

## Architektur-Prompt für den Umbau

```text
Ziel: Der Code folgt den Schichten aus AGENTS.md.

Vorgaben:
- focuslist/routes.py: alle Routen als Blueprint "tasks", ohne Fachlogik
- focuslist/tasks.py: anlegen, erledigen, filtern, offene zählen, nächste ID
- focuslist/store.py: nur lesen und schreiben
- focuslist/__init__.py: nur create_app()
- genau eine Filterfunktion für Seite und API
- Verhalten bleibt gleich, mit zwei Ausnahmen: neue ID = größte ID + 1,
  unbekannte ID liefert 404
- keine neuen Pakete, Aussehen der Seite unverändert

Fertig, wenn: python -m pytest ist grün und die Seite sieht aus wie vorher.
Nenne zuerst die betroffenen Dateien und die Reihenfolge.
```

| Teil | Wirkung |
| --- | --- |
| Zielstruktur mit Dateinamen | der Agent erfindet keine eigene Aufteilung |
| „Verhalten bleibt gleich“ | keine heimlichen neuen Funktionen |
| Ausnahmen einzeln genannt | gewollte Änderungen sind sichtbar |
| „Fertig, wenn“ | messbares Ende |

## Ein Feature, vier Dateien

„Aufgabe löschen“ berührt jede Schicht. So ist das Feature in v1 verteilt:

| Datei | Neu |
| --- | --- |
| `focuslist/routes.py` | Route `POST /tasks/<id>/delete` |
| `focuslist/tasks.py` | Funktion `delete_task()` |
| `focuslist/templates/index.html` | Button „Löschen“ |
| `tests/test_delete.py` | vier Tests |

Route und Service aus v1:

```python
@bp.post("/tasks/<int:task_id>/delete")
def delete(task_id):
    if not service.delete_task(data_path(), task_id):
        abort(404)
    flash("Aufgabe gelöscht.")
    return redirect(url_for("tasks.index"))
```

```python
def next_id(tasks):
    return max((t["id"] for t in tasks), default=0) + 1


def delete_task(path, task_id):
    tasks = load_tasks(path)
    remaining = [t for t in tasks if t["id"] != task_id]
    if len(remaining) == len(tasks):
        return False
    save_tasks(path, remaining)
    return True
```

## Diff über mehrere Dateien lesen

![VS Code, Agent-Sitzung: links die Antwort des Agenten, in der Mitte der Diff von index.html, rechts die Liste der geänderten Dateien](https://code.visualstudio.com/assets/docs/agents/agents-quickstart/review-changes-panel.png)
_Quelle: VS Code Docs, „Agents quickstart“ (https://code.visualstudio.com/docs/agents/quickstart), Microsoft, CC BY 3.0 US, abgerufen am 07.11.2026._

Lesereihenfolge: erst die Liste der Dateien, dann die Tests, dann Service und Route, zuletzt das Template.

| Prüffrage | Warnsignal |
| --- | --- |
| Gehört jede Datei zum Auftrag? | `requirements.txt` oder `data/tasks.json` geändert |
| Ruft die Route nur den Service auf? | `load_tasks` in `routes.py` |
| Sind alte Tests unverändert? | Test gelöscht oder Erwartung angepasst |

## Typische Fehler

| Symptom | Ursache | Lösung |
| --- | --- | --- |
| Umbau und Feature in einem Diff | beides in einem Auftrag | zwei Aufträge, dazwischen testen |
| `BuildError` mit `url_for` | im Blueprint heißt die Route anders | `url_for("tasks.index")` statt `url_for("index")` |
| roter Button ohne Farbe | CSS nicht gebaut | `npm run build:css` |
| Agent ändert Tests, damit sie grün werden | Ziel falsch verstanden | Undo, „Tests nicht ändern“ ergänzen |

## Übung

**Dauer:** ca. 22 Minuten · **Start:** FocusList mit den Regeln aus Lab 4.1 und 4.2 · **Referenz:** `project/focuslist/steps/m04/`

1. Öffne eine neue Sitzung, wähle **Plan** und sende den Architektur-Prompt. Prüfe, ob der Plan nur die genannten Dateien ändert.
2. Lass den Plan umsetzen, lies den Diff und führe `python -m pytest` aus. Nimm die Änderungen mit **Keep** an.
3. Sende danach in **Agent**: „Ergänze einen Button ‚Löschen‘, der eine Aufgabe entfernt. Halte dich an AGENTS.md und schreibe Tests.“
4. Lies den Diff in der Reihenfolge von oben und nimm ihn mit **Keep** an.
5. Baue das CSS, führe die Tests aus, lösche im Browser eine Aufgabe und lege eine neue an.

**Checkpoint:** Es gibt `routes.py`, `tasks.py` und `store.py`, der Button „Löschen“ funktioniert, alle Tests sind grün. Das ist FocusList v1.

![FocusList v1 im Browser: Jede Aufgabe hat einen roten Button „Löschen“ neben „Erledigt“](../assets/images/m04/v1-browser.png)
_Quelle: eigener Screenshot, FocusList v1, 13.12.2026._

<details>
<summary>Lösungsweg</summary>

Erwartete Ausgabe im Referenzstand:

```text
.....                                                                    [100%]
5 passed in 0.09s
```

Die vier neuen Tests prüfen: Aufgabe verschwindet, Hinweis erscheint, unbekannte Nummer liefert 404, die nächste Nummer ist eindeutig.

Stand der Status-quo-Liste: Zeile 4 und 5 sind behoben. Für Zeile 1 gibt es jetzt eine Regel; die alte Stelle mit `|safe` ist noch da.

Umbau misslungen? Stand v1 im Ordner der Kursunterlagen holen, danach „Start“ in der `README.md` ausführen:

```bash
python3 project/focuslist/catch_up.py m05 $HOME/kurs/focuslist-v1
```

</details>

## Fazit

- Zielstruktur, Grenzen und „Verhalten bleibt gleich“ machen einen Umbau sicher.
- Erst umbauen, dann erweitern, dazwischen testen.
- Das Repository-Pattern hält den Speicherort an einer Stelle.
