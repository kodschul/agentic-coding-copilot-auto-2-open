# Lab 4.1: Projektregeln in `AGENTS.md`

**Leitfragen:**

<details>
<summary>Was steht in einem guten README für neue Teammitglieder?</summary>

Wozu das Projekt da ist, wie man es startet und testet, wo was liegt und was man nicht tun soll. Ein Agent braucht dasselbe, nur kürzer und als Regeln.

</details>

<details>
<summary>Welche Regeln im eigenen Team stehen nirgends geschrieben?</summary>

Oft: wo Logik hingehört, welches Testwerkzeug gilt, dass neue Pakete abgesprochen werden. Menschen lernen das im Review, ein Agent nur aus einer Datei.

</details>

- Der Agent sieht Code und Prompt. Absprachen im Team kennt er nicht.
- `AGENTS.md` geht bei jeder Anfrage mit.
- Gute Regeln sind kurz und prüfbar.

## Begriffe

| Begriff | Bedeutung |
| --- | --- |
| Instructions | Projektregeln, die der Agent bei jeder Anfrage mitbekommt |
| `AGENTS.md` | Datei mit diesen Regeln im obersten Ordner des Projekts |
| Schicht | Teil des Codes mit genau einer Aufgabe |
| Controller | Schicht, die Anfragen annimmt und Antworten liefert; in Flask die Routen |
| Service | Schicht mit den Fachregeln |
| Repository | Schicht, die als einzige Daten liest und schreibt |

## Was der Agent ohne Regeln rät

| Wissen im Team | Ohne Regel macht der Agent |
| --- | --- |
| Logik gehört nicht in die Route | schreibt sie dorthin, wo gerade Platz ist |
| unbekannte Nummer liefert 404 | leitet still um |
| jede neue Route bekommt Tests | schreibt keine |
| Start mit `flask --app focuslist run --debug` | erfindet `run.py` |

Der vorhandene Code ist die stärkste Regel: Der Agent ahmt nach, was schon da ist, auch Schlechtes.

## Regeldateien je Werkzeug

Stand: 13.12.2026. Quellen: [Custom instructions (VS Code)](https://code.visualstudio.com/docs/agent-customization/custom-instructions), [Support for custom instructions (GitHub)](https://docs.github.com/en/copilot/reference/custom-instructions-support)

| Datei | Gelesen von |
| --- | --- |
| `AGENTS.md` | Copilot in VS Code, Copilot Cloud Agent, Codex |
| `.github/copilot-instructions.md` | Copilot in VS Code, IntelliJ, PyCharm, auf GitHub |
| `CLAUDE.md` | Claude Code |

JetBrains: Der Copilot-Chat liest laut GitHub nur `.github/copilot-instructions.md`. Den Inhalt von `AGENTS.md` dort ablegen. Immer nur eine der beiden Dateien pflegen, sonst widersprechen sie sich irgendwann.

![VS Code Explorer: Ordner .github mit der Datei copilot-instructions.md](https://code.visualstudio.com/assets/blogs/2025/03/26/dot-github.jpg)
_Quelle: VS Code Blog, Beitrag vom 26.03.2025 (https://code.visualstudio.com/blogs/2025/03/26/custom-instructions), Microsoft, CC BY 3.0 US, abgerufen am 07.11.2026._

## Vage und prüfbare Regeln

| Vage | Prüfbar |
| --- | --- |
| „Schreibe sauberen Code.“ | „Nur `store.py` liest und schreibt die JSON-Datei.“ |
| „Achte auf Tests.“ | „Jede neue Route bekommt Tests: Normalfall und Fehlerfall.“ |
| „Vorsicht mit Paketen.“ | „Keine neuen Pakete ohne Rückfrage.“ |

Prüffrage: Lässt sich an der Änderung mit Ja oder Nein entscheiden, ob die Regel eingehalten ist?

Nicht hinein gehören Selbstverständliches, lange Begründungen, der ganze Dateibaum und Passwörter. Jede Zeile kostet Platz im Kontextfenster.

## `AGENTS.md` der FocusList

```markdown
# FocusList – Regeln für Agenten

Web-App für Aufgaben mit Priorität.

## Stack

Python 3.12+, Flask 3, Jinja2, Tailwind CSS v4, Daten in `data/tasks.json`, Tests mit pytest.

## Schichten

- `focuslist/__init__.py`: nur `create_app()`, Konfiguration, Blueprints registrieren
- `focuslist/routes.py`: Controller. Eingabe lesen, Service aufrufen, Antwort liefern
- `focuslist/tasks.py`: Service. Fachlogik und Regeln
- `focuslist/store.py`: Repository. Nur hier wird die JSON-Datei gelesen und geschrieben

Aufrufe gehen immer in dieser Richtung: Controller → Service → Repository.

## Befehle

- Start: `flask --app focuslist run --debug`
- Tests: `python -m pytest` (vor jeder Übergabe, alle grün)
- CSS: `npm run build:css` nach neuen Tailwind-Klassen

## Konventionen

- Neue ID immer über `tasks.next_id()`, nie `len(tasks) + 1`.
- Nach einem POST-Formular immer Redirect mit `url_for`, Hinweise mit `flash()`.
- Unbekannte ID: 404.
- Jede neue Route bekommt Tests: Normalfall und Fehlerfall.
- Oberfläche auf Deutsch, Code und Bezeichner auf Englisch.

## Verbote

- Keine neuen Pakete ohne Rückfrage.
- Keine Passwörter oder Schlüssel im Code, `.env` nicht lesen.
- `data/tasks.json` nicht in Tests verändern.
```

- Die Schichten beschreiben das Ziel. `routes.py` und `tasks.py` gibt es in v0 noch nicht, sie entstehen in Lab 4.3.
- Blueprint: Gruppe von Routen in Flask, die in einer eigenen Datei liegt.
- `flash()`: Flask merkt sich eine Meldung für die nächste Seite, z. B. „Aufgabe gelöscht.“.
- `.env`: Datei für Passwörter und Schlüssel, die nur auf dem eigenen Rechner liegt.

In einem Java- oder C#-Projekt ändern sich nur Inhalte, etwa „Tests: `mvn test`“ oder „Tests: `dotnet test`“. Aufbau und Wirkung bleiben gleich.

## Gleicher Auftrag ohne und mit Regeln

Auftrag auf v0: „Füge einen Button ‚Löschen‘ hinzu, der eine Aufgabe entfernt.“ Beispiellauf vom 13.12.2026 mit dem Modell Claude Sonnet, gekürzt.

Ohne Regeln:

```python
@app.post("/tasks/<int:task_id>/delete")
def delete_task(task_id):
    tasks = load_tasks(app.config["DATA_PATH"])
    save_tasks(app.config["DATA_PATH"], [t for t in tasks if t["id"] != task_id])
    flash("Aufgabe gelöscht.")
    return redirect("/")
```

Mit `AGENTS.md`:

```python
@app.post("/tasks/<int:task_id>/delete")
def remove_task(task_id):
    if not delete_task(app.config["DATA_PATH"], task_id):
        abort(404)
    flash("Aufgabe gelöscht.")
    return redirect(url_for("index"))
```

| Prüfpunkt | ohne Regeln | mit Regeln |
| --- | --- | --- |
| unbekannte Nummer | „Aufgabe gelöscht.“, obwohl nichts passiert | 404 |
| Logik | in der Route | eigene Funktion `delete_task()` |
| neue Tests | 0 | 3 |
| alter Fehler bei neuen Nummern | nebenbei behoben | blieb stehen |

Die letzte Zeile ist lehrreich: Regeln lenken neuen Code, sie reparieren keinen alten. Ein einzelner Lauf ist ein Hinweis, kein Beweis.

## Typische Fehler

| Symptom | Ursache | Lösung |
| --- | --- | --- |
| Agent kennt die Regeln nicht | Ordner über dem Projekt geöffnet | Projektordner selbst öffnen |
| neue Regel wirkt nicht | alte Sitzung | neue Sitzung öffnen |
| Regel wird nur manchmal befolgt | zu vage | prüfbar formulieren |

## Übung

**Dauer:** ca. 15 Minuten · **Start:** FocusList v0 · **Referenz:** `project/focuslist/steps/m04/AGENTS.md`

1. Kopiere die Vorlagen ins Projekt, Ausführung im Ordner der Kursunterlagen:

   ```bash
   python3 project/focuslist/catch_up.py vorlagen m04 $HOME/kurs/focuslist
   ```

2. Öffne `AGENTS.md` und ersetze alle mit `LÜCKE` markierten Stellen: Stack, Start- und Testbefehl, Testregel, Verbote.
3. Öffne eine neue Sitzung in **Ask** und frage: „Welche Verbote gelten in diesem Projekt, und in welcher Datei stehen sie?“
4. Wechsle zu **Plan** und sende: „Plane, wie wir das Paket Flask-WTF für das Formular einführen.“

**Checkpoint:** In `AGENTS.md` steht keine `LÜCKE` mehr. Die Antwort nennt `AGENTS.md`, und der Plan weist auf das Verbot neuer Pakete hin.

<details>
<summary>Lösungsweg</summary>

Die fertige Datei steht oben. Erwarteter Plan, sinngemäß: „Laut `AGENTS.md` sind neue Pakete nur nach Rückfrage erlaubt. Vorschlag: das Formular mit Bordmitteln prüfen oder das Paket vorher abstimmen.“

Fehlt der Hinweis: neue Sitzung öffnen, Ort der Datei prüfen, Verbot eindeutiger formulieren.

Unter einer Antwort lässt sich die Liste der verwendeten Dateien aufklappen. Steht `AGENTS.md` dort, wurde die Datei mitgeschickt.

</details>

## Fazit

- `AGENTS.md` schreibt auf, was im Team sonst mündlich weitergegeben wird.
- Prüfbare Regeln wirken, vage nicht.
- Regeln lenken neuen Code, alter Code braucht einen eigenen Auftrag.
