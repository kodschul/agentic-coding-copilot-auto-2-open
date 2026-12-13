# Lab 5.4: REST-Service für Aufgaben

**Leitfragen:**

<details>
<summary>Was muss feststehen, bevor zwei Teams gegen dieselbe Schnittstelle entwickeln?</summary>

Adressen, Felder, erlaubte Werte und die Antworten im Fehlerfall. Steht das fest, können beide Seiten gleichzeitig arbeiten.

</details>

<details>
<summary>Was antwortet ein guter Dienst, wenn die Anfrage falsch ist?</summary>

Eine eindeutige Absage mit Grund, z. B. „Der Titel darf nicht leer sein.“ Er speichert nichts und stürzt nicht ab.

</details>

- Ein REST-Service stellt Daten über feste Adressen bereit, hier die Aufgaben.
- Der Vertrag steht zuerst. Agent, Tests und Doku folgen ihm.
- Ergebnis ist FocusList v2.

## Begriffe

| Begriff | Bedeutung |
| --- | --- |
| REST | Bauart für Web-Schnittstellen: Adresse = Sache, Methode = was damit geschieht |
| Methode | `GET` lesen, `POST` anlegen, `PUT` ersetzen, `DELETE` löschen |
| Statuscode | dreistellige Antwort des Servers |
| `Location` | Kopfzeile der Antwort mit der Adresse der neuen Aufgabe |

| Statuscode | Bedeutung |
| --- | --- |
| 200 | in Ordnung |
| 201 | angelegt |
| 204 | erledigt, kein Inhalt |
| 400 | Anfrage falsch |
| 404 | nicht gefunden |

## Vertrag für `/api/tasks`

| Methode | Pfad | Wirkung | Erfolg | Fehler |
| --- | --- | --- | --- | --- |
| GET | `/api/tasks?status=all\|open\|done` | Liste, optional gefiltert | 200 | 400 |
| POST | `/api/tasks` | Aufgabe anlegen | 201 mit `Location` | 400 |
| GET | `/api/tasks/<id>` | eine Aufgabe | 200 | 404 |
| PUT | `/api/tasks/<id>` | `title`, `priority`, `done` ersetzen | 200 | 400, 404 |
| DELETE | `/api/tasks/<id>` | Aufgabe löschen | 204 ohne Inhalt | 404 |

Regeln für die Felder, dieselben wie in Lab 5.3:

- `title`: 1 bis 100 Zeichen, Leerzeichen am Rand werden entfernt
- `priority`: `low`, `medium` oder `high`; beim Anlegen ohne Angabe `medium`
- `done`: `true` oder `false`
- Fehler haben immer dieselbe Form: `{"errors": ["Der Titel darf nicht leer sein."]}`

## Schichten des REST-Service

```mermaid
flowchart LR
    C["anderes Programm"] -- "JSON" --> A["api.py<br/>Controller"]
    A --> T["tasks.py<br/>Service: Regeln"]
    T --> S["store.py<br/>Repository"]
    S --> J["tasks.json"]
```

Webseite und API nutzen dieselbe Datei `tasks.py`. Die Regeln stehen also nur einmal im Projekt.

Beispiel aus v2, Anlegen einer Aufgabe in `focuslist/api.py`:

```python
@bp.post("")
def create():
    data = read_body()
    title, errors = service.validate(data.get("title"), data.get("priority", "medium"))
    if errors:
        return error(400, *errors)
    task = service.add_task(data_path(), title, data.get("priority", "medium"))
    return jsonify(task), 201, {"Location": url_for("api.get_one", task_id=task["id"])}
```

Lesart: Daten holen, Regeln prüfen, bei Verstoß 400, sonst speichern und 201 antworten.

## Typische Fehler

| Symptom | Ursache | Lösung |
| --- | --- | --- |
| 404 für jede Adresse | Blueprint nicht registriert | Agent: „`api`-Blueprint in `create_app()` registrieren“ |
| alte und neue Route `/api/tasks` doppelt | Route in `routes.py` blieb stehen | alte Route entfernen |
| 500 bei falschem JSON | Eingabe nicht geprüft | Fall als Test ergänzen, Code beheben |
| Regeln stehen in `api.py` | Schichten verletzt | auf `AGENTS.md` verweisen, Regeln nach `tasks.py` |
| `curl` mit JSON scheitert unter Windows | Anführungszeichen in PowerShell 5 | PowerShell 7 und `curl.exe` nutzen |

## Übung

**Dauer:** ca. 40 Minuten · **Start:** FocusList v1 mit `test-writer` · **Referenz:** `project/focuslist/steps/m05/`

1. **Plan (5 Min.):** Öffne eine neue Sitzung, wähle **Plan** und sende den Auftrag zusammen mit dem Vertrag von oben (Tabelle und Regeln):

   ```text
   Ziel: vollständiger REST-Service für Aufgaben nach diesem Vertrag.
   <Tabelle und Regeln einfügen>
   Vorgaben: Controller in focuslist/api.py als Blueprint, Regeln als validate()
   in tasks.py, Repository-Funktionen in store.py. Alte Route /api/tasks aus
   routes.py entfernen. Keine neuen Pakete, Webseite unverändert.
   Fertig, wenn: alle Endpunkte antworten wie im Vertrag und pytest ist grün.
   ```

2. **Bauen (15 Min.):** Lass den Plan umsetzen. Prüfe im Diff, ob die Regeln in `tasks.py` stehen, und nimm die Änderungen an.
3. **Testen (8 Min.):** Sende `/test-writer alle Endpunkte unter /api/tasks, mit den Regelfällen aus cross-language/TaskRulesTest.java`.
4. **Aufrufen (5 Min.):** Starte die App und prüfe drei Aufrufe im Terminal (Windows: `curl.exe`):

   ```bash
   curl -i http://127.0.0.1:5000/api/tasks/1
   curl -i -X POST http://127.0.0.1:5000/api/tasks -H "Content-Type: application/json" -d '{"title": "   "}'
   curl -i http://127.0.0.1:5000/api/tasks/99
   ```

5. **Dokumentieren (5 Min.):** Sende: „Beschreibe die API in `docs/api.md`: Felder, Endpunkte als Tabelle, Fehlerform, drei `curl`-Beispiele.“

**Checkpoint nach 25 Minuten:** `GET` und `POST` antworten. **Am Ende:** Alle Tests sind grün, die drei Aufrufe liefern 200, 400 und 404, `docs/api.md` existiert.

![Terminal: drei curl-Aufrufe der API mit den Antworten 200 OK, 400 BAD REQUEST und 404 NOT FOUND, jeweils mit JSON](../assets/images/m05/api.png)
_Quelle: eigener Screenshot, FocusList v2, 13.12.2026._

<details>
<summary>Lösungsweg</summary>

Prüffunktion in `focuslist/tasks.py`, nach demselben Vertrag wie die Java-Version:

```python
def validate(title, priority):
    title = title.strip() if isinstance(title, str) else ""
    errors = []
    if not title:
        errors.append("Der Titel darf nicht leer sein.")
    elif len(title) > MAX_TITLE:
        errors.append(f"Der Titel darf höchstens {MAX_TITLE} Zeichen lang sein.")
    if priority not in PRIORITIES:
        errors.append("Die Priorität muss niedrig, mittel oder hoch sein.")
    return title, errors
```

Testlauf der Referenz:

```text
35 passed in 0.29s
```

Die eigene Anzahl weicht ab. Wichtig ist, dass jeder Endpunkt einen Fehlerfall hat.

Reicht die Zeit nicht: Stand v2 im Ordner der Kursunterlagen holen, danach „Start“ in der `README.md` ausführen:

```bash
python3 project/focuslist/catch_up.py m06 $HOME/kurs/focuslist-m06
```

</details>

## Fazit

- Ein Vertrag ist der beste Kontext für Agent, Tests und Doku.
- Falsche Anfragen sind der Normalfall: 400 und 404 gehören zum Vertrag.
- Status-quo-Liste: Zeile 2 ist für die API behoben, Zeile 6 zur Hälfte (Tests vorhanden, unabhängige Prüfung fehlt).
