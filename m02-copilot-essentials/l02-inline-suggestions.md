# Lab 2.2: Ghost Text und Next Edit Suggestions

**Leitfragen:**

<details>
<summary>Wann hilft eine Vervollständigung, wann lenkt sie ab?</summary>

Sie hilft bei vorhersehbarem Code: Wiederholungen, bekannte Muster, kurze Hilfsfunktionen. Sie lenkt ab, wenn man gerade eine eigene Lösung entwirft oder Text schreibt.

</details>

<details>
<summary>Woran erkennt man, dass ein Vorschlag nur gut aussieht?</summary>

Er passt formal, nutzt aber falsche Feldnamen oder vergisst Grenzfälle, etwa die leere Liste. Prüffrage: Gibt es diese Namen im Projekt wirklich?

</details>

- Ghost Text ist ein grauer Vorschlag an der Cursor-Position.
- Er lässt sich ganz, Wort für Wort oder gar nicht annehmen.
- Ein Kommentar und ein sprechender Name steuern den Vorschlag.

## Begriffe

| Begriff | Bedeutung |
| --- | --- |
| Ghost Text | grauer Code-Vorschlag, der beim Tippen erscheint |
| Next Edit Suggestion (NES) | Vorschlag für die nächste Änderung an einer anderen Stelle der Datei, z. B. nach dem Umbenennen einer Variable |

![Ghost Text in VS Code: grauer Funktionsrumpf unter dem Funktionskopf, darüber eine Leiste mit Alternativen sowie „Accept“ und „Accept Word“](https://code.visualstudio.com/assets/docs/editing/inline-suggestions/copilot-hover-highlight.png)
_Quelle: VS Code Docs, „Inline suggestions from GitHub Copilot in VS Code“ (https://code.visualstudio.com/docs/editing/ai-powered-suggestions), Microsoft, CC BY 3.0 US, abgerufen am 07.11.2026._

![Next Edit Suggestion: Nach dem Umbenennen der Klasse in Point3D schlägt Copilot einen zusätzlichen Parameter in der Konstruktorzeile vor](https://code.visualstudio.com/assets/docs/editing/inline-suggestions/point3d.png)
_Quelle: VS Code Docs, „Inline suggestions from GitHub Copilot in VS Code“ (https://code.visualstudio.com/docs/editing/ai-powered-suggestions), Microsoft, CC BY 3.0 US, abgerufen am 07.11.2026._

Oben Ghost Text mit Auswahlleiste, unten eine Next Edit Suggestion: Der Pfeil am Rand zeigt auf die nächste passende Stelle.

## Tasten für Vorschläge

Stand: 13.12.2026, Standardbelegung. Quelle: [Keyboard shortcuts for GitHub Copilot](https://docs.github.com/en/copilot/reference/keyboard-shortcuts)

| Aktion | Windows, Linux | macOS | JetBrains |
| --- | --- | --- | --- |
| ganz annehmen | Tab | Tab | Tab |
| nächstes Wort annehmen | Ctrl+→ | Cmd+→ | in der Keymap unter „Copilot“ nachsehen |
| ablehnen | Esc | Esc | Esc |
| nächste Alternative | Alt+] | Option+] | Alt+], macOS Option+] |

Andere Belegung in der eigenen IDE? VS Code zeigt sie in der Befehlspalette unter „Preferences: Open Keyboard Shortcuts“.

## Vorschläge mit Kommentar und Namen steuern

| Technik | Beispiel |
| --- | --- |
| Kommentar davor | `# Anzahl der offenen Aufgaben zählen` |
| sprechender Name | `def count_open(tasks):` statt `def f(x):` |
| passende Datei geöffnet | `data/tasks.json` zeigt Copilot die echten Feldnamen |

Ohne geöffnete Daten rät Copilot den Feldnamen, etwa `completed` oder `status`. In der FocusList heißt das Feld `done`.

Wer gerade nachdenkt, pausiert die Vorschläge: Copilot-Symbol in der Statusleiste → **Snooze**.

## Übung

**Dauer:** ca. 8 Minuten · **Start:** FocusList aus Lab 2.1, App läuft · **Referenz:** `project/focuslist/steps/m02/focuslist/`

1. Öffne `data/tasks.json` in einem Tab und `focuslist/store.py` in einem zweiten.
2. Schreibe ans Ende von `store.py` den Kommentar `# Anzahl der offenen Aufgaben zählen` und darunter `def count_open(tasks):`. Nimm den Vorschlag Wort für Wort an.
3. Ergänze in `focuslist/__init__.py` den Import `count_open` und gib beim Rendern `open_count=count_open(tasks)` mit.
4. Zeige den Wert in `focuslist/templates/index.html` direkt unter der Überschrift an: `{{ open_count }} offene Aufgaben`.
5. Lade die Seite neu und führe `python -m pytest` aus.

**Checkpoint:** Unter der Überschrift steht „2 offene Aufgaben“, der Test ist grün.

![FocusList mit Zähler: Unter der Überschrift „Meine Aufgaben“ steht „2 offene Aufgaben“, darunter drei Karten](../assets/images/m02/counter.png)
_Quelle: eigener Screenshot, FocusList nach Lab 2.2, 13.12.2026._

<details>
<summary>Lösungsweg</summary>

`focuslist/store.py`:

```python
# Anzahl der offenen Aufgaben zählen
def count_open(tasks):
    return sum(1 for task in tasks if not task["done"])
```

`focuslist/__init__.py`:

```python
from .store import count_open, load_tasks

# in der Route index():
return render_template("index.html", tasks=tasks, open_count=count_open(tasks))
```

`focuslist/templates/index.html`:

```html
<h1 class="text-2xl font-bold">Meine Aufgaben</h1>
<p class="mb-6 text-slate-500">{{ open_count }} offene Aufgaben</p>
```

Die Zahl ist 2, weil die dritte Beispielaufgabe schon erledigt ist.

Erscheint kein Ghost Text: Copilot-Symbol in der Statusleiste prüfen, anmelden oder „Snooze“ aufheben.

</details>

## Fazit

- Tab für den ganzen Vorschlag, wortweise für Teile, Esc zum Ablehnen.
- Kommentar, Name und geöffnete Dateien bestimmen die Qualität.
- Jeder angenommene Vorschlag ist eigener Code: Feldnamen und Grenzfälle prüfen.
