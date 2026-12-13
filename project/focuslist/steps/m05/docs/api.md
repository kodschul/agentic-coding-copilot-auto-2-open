# REST-API der FocusList

Basisadresse lokal: `http://127.0.0.1:5000`. Alle Daten sind JSON.

## Aufgabe

| Feld | Typ | Regel |
| --- | --- | --- |
| `id` | Zahl | vergibt der Server |
| `title` | Text | 1 bis 100 Zeichen, Leerzeichen am Rand werden entfernt |
| `priority` | Text | `low`, `medium` oder `high`; beim Anlegen ohne Angabe `medium` |
| `done` | Wahrheitswert | `true` oder `false`; beim Anlegen immer `false` |

## Endpunkte

| Methode | Pfad | Wirkung | Erfolg | Fehler |
| --- | --- | --- | --- | --- |
| GET | `/api/tasks?status=all\|open\|done` | Liste, optional gefiltert | 200 | 400 |
| POST | `/api/tasks` | Aufgabe anlegen | 201 mit `Location` | 400 |
| GET | `/api/tasks/<id>` | eine Aufgabe | 200 | 404 |
| PUT | `/api/tasks/<id>` | `title`, `priority`, `done` ersetzen | 200 | 400, 404 |
| DELETE | `/api/tasks/<id>` | Aufgabe löschen | 204 ohne Inhalt | 404 |

Fehler haben immer dieselbe Form:

```json
{"errors": ["Der Titel darf nicht leer sein."]}
```

## Beispiele

```bash
curl http://127.0.0.1:5000/api/tasks/1
curl -X POST http://127.0.0.1:5000/api/tasks -H "Content-Type: application/json" -d '{"title": "Bericht schreiben", "priority": "high"}'
curl -X DELETE http://127.0.0.1:5000/api/tasks/4
```
