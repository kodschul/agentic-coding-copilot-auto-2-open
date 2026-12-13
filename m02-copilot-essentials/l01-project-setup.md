# Lab 2.1: Copilot einrichten und FocusList starten

**Leitfragen:**

<details>
<summary>Wo sieht man in einem fremden Projekt zuerst nach?</summary>

In `README.md` (Start und Test), dann in der Liste der Pakete, dann im Einstiegspunkt und in den Tests. Ein Agent geht genauso vor.

</details>

<details>
<summary>Welche Ordner sollte ein Werkzeug beim Suchen besser überspringen?</summary>

Alles, was installiert oder erzeugt wird: `node_modules`, `.venv`, fertige CSS-Dateien. Dort steht viel Text, der nichts über das Projekt sagt.

</details>

- Copilot arbeitet in VS Code und in JetBrains-IDEs; die meisten Bausteine des Kurses funktionieren in beiden.
- Ein aufgeräumter Workspace hilft Mensch und Agent: ein Projekt pro Fenster, erzeugte Ordner ausgeblendet.
- FocusList ist das Kursprojekt: eine Web-App für Aufgaben in Python. Sie wächst über beide Tage.

## Begriffe

| Begriff | Bedeutung |
| --- | --- |
| Workspace | Ordner, der in der IDE geöffnet ist; der Agent sucht und arbeitet darin |
| Flask | kleines Python-Framework für Web-Apps |
| Route | Adresse der App mit dem Code, der die Antwort erzeugt, z. B. `GET /` |
| Template | HTML-Vorlage mit Platzhaltern, die der Server mit Daten füllt |
| Tailwind CSS | fertige kleine Klassen direkt im HTML, z. B. `bg-white`; ein Build erzeugt daraus `static/app.css` |
| venv | eigene Python-Umgebung des Projekts, getrennt vom System |
| `pytest` | Werkzeug, das Python-Tests ausführt |

## Copilot in VS Code und JetBrains

Stand: 13.12.2026, jeweils neueste Version. Quelle: [Copilot customization cheat sheet](https://docs.github.com/en/copilot/reference/customization-cheat-sheet), [Copilot feature matrix](https://docs.github.com/en/copilot/reference/copilot-feature-matrix)

| Funktion im Kurs | VS Code | IntelliJ, PyCharm | Lab |
| --- | --- | --- | --- |
| Vorschläge beim Tippen | ja | ja | 2.2 |
| Chat und Agent-Modus | ja | ja | 2.3 |
| Checkpoints | ja | ja | 2.4 |
| Instructions | ja | Vorschau | 4.1 |
| Skills | ja | Vorschau | 5.1 |
| Custom Agents, Subagents | ja | Vorschau | 7.1 |
| Hooks | Vorschau | nein | 8.1 |
| MCP | ja | ja | 8.2 |

- „Vorschau“ heißt: nutzbar, kann sich aber noch ändern.
- JetBrains bündelt die Dateien im Copilot-Chat unter dem Zahnrad → **Customizations**.
- Die Handouts zeigen VS Code. Wo JetBrains abweicht, steht es dabei. Modul 8 braucht wegen der Hooks VS Code.

## Workspace für den Agenten aufräumen

| Maßnahme | Warum |
| --- | --- |
| nur den Projektordner öffnen, nicht den Ordner darüber | der Agent findet Projektregeln nur in der Wurzel und sucht nicht in fremden Projekten |
| erzeugte Ordner von der Suche ausnehmen | weniger Treffer, weniger unnützer Text im Kontextfenster |
| empfohlene Erweiterungen im Projekt festhalten | alle im Team arbeiten mit denselben Werkzeugen |

`.vscode/settings.json` der FocusList:

```json
{
  "files.exclude": {
    "**/__pycache__": true,
    "**/.pytest_cache": true
  },
  "search.exclude": {
    "**/node_modules": true,
    "**/.venv": true,
    "static/app.css": true
  },
  "python.testing.pytestEnabled": true,
  "editor.formatOnSave": true
}
```

`files.exclude` blendet Ordner im Explorer aus, `search.exclude` nimmt sie aus der Suche. Die zweite Datei `.vscode/extensions.json` nennt drei Erweiterungen: Copilot, Python und Tailwind. VS Code schlägt sie beim Öffnen des Projekts vor.

JetBrains: Rechtsklick auf `.venv` und `node_modules` → **Mark Directory as** → **Excluded**.

## Aufbau der FocusList

```mermaid
flowchart LR
    B["Browser"] -- "GET /" --> S["Route<br/>focuslist/__init__.py"]
    S --> D["Speicher<br/>focuslist/store.py"]
    D --> J["data/tasks.json"]
    S --> T["Template<br/>templates/index.html"]
    T -- "HTML" --> B
```

| Pfad | Inhalt |
| --- | --- |
| `focuslist/__init__.py` | baut die App und enthält die Route `/` |
| `focuslist/store.py` | liest und schreibt die Aufgaben |
| `focuslist/templates/` | HTML-Vorlagen |
| `data/tasks.json` | drei Beispielaufgaben |
| `tests/` | ein Test mit eigenen Beispieldaten |

Eine Aufgabe hat vier Felder:

```json
{ "id": 1, "title": "Kursunterlagen lesen", "priority": "high", "done": false }
```

![FocusList im Browser: Kopfzeile „FocusList“, Überschrift „Meine Aufgaben“ und drei weiße Karten mit Titel und Priorität](../assets/images/m02/start-browser.png)
_Quelle: eigener Screenshot, FocusList Startstand, 13.12.2026._

## Typische Fehler

| Symptom | Ursache | Lösung |
| --- | --- | --- |
| `flask: command not found` | venv nicht aktiv | `source .venv/bin/activate`, Windows `.venv\Scripts\Activate.ps1` |
| Seite ohne Farben und Karten | `static/app.css` fehlt | `npm install`, danach `npm run build:css` |
| `Address already in use` | Port 5000 belegt, auf macOS oft durch AirPlay | `flask --app focuslist run --debug --port 5001` |
| Befehle finden das Projekt nicht | Terminal steht im falschen Ordner | in den Ordner `focuslist` mit der Datei `pyproject.toml` wechseln |

## Übung

**Dauer:** ca. 15 Minuten · **Start:** Ordner der Kursunterlagen · **Referenz:** `project/focuslist/steps/m02/.vscode/`

1. Erzeuge das Projekt im Ordner der Kursunterlagen, falls es aus dem Setup noch fehlt:

   ```bash
   python3 project/focuslist/catch_up.py m02 $HOME/kurs/focuslist       # Windows: python
   ```

2. Öffne `$HOME/kurs/focuslist` in der IDE und richte das Projekt im Terminal ein (Windows: `python -m venv .venv` und `.venv\Scripts\Activate.ps1`):

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   python -m pip install -r requirements.txt
   npm install
   npm run build:css
   ```

3. Starte die App und öffne <http://127.0.0.1:5000>. Führe in einem zweiten Terminal mit aktiver venv den Test aus:

   ```bash
   flask --app focuslist run --debug
   python -m pytest
   ```

4. Erstelle den Ordner `.vscode` und lege darin `settings.json` mit dem Inhalt von oben an. JetBrains: schließe die beiden Ordner wie beschrieben aus.
5. Öffne den Copilot-Chat und frage: „Wo werden die Aufgaben dieser App gespeichert?“

**Checkpoint:** Der Browser zeigt drei Aufgaben, der Test meldet `1 passed`, und die Antwort nennt `data/tasks.json` oder `store.py`.

<details>
<summary>Lösungsweg</summary>

Erwartete Testausgabe:

```text
.                                                                        [100%]
1 passed in 0.04s
```

Beide Dateien für `.vscode` gibt es auch als Vorlage, Ausführung im Ordner der Kursunterlagen:

```bash
python3 project/focuslist/catch_up.py vorlagen m02 $HOME/kurs/focuslist
```

Typische Antwort im Chat: „Die Aufgaben liegen in `data/tasks.json`. Gelesen und geschrieben wird die Datei in `focuslist/store.py` mit `load_tasks()` und `save_tasks()`.“

</details>

## Fazit

- Ein Setup ist fertig, wenn App, Test und Copilot sichtbar antworten.
- Ein Projekt pro Fenster und ausgeblendete Ordner helfen dem Agenten beim Suchen.
- FocusList startet klein: Liste, Speicher, ein Test.
