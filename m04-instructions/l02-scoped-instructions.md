# Lab 4.2: Regeln für Tests und Templates

**Leitfragen:**

<details>
<summary>Gelten für Testcode dieselben Regeln wie für Produktcode?</summary>

Teilweise. Sprache und Verbote gelten überall. Tests haben zusätzlich eigene Regeln, etwa für Testdaten und Namen.

</details>

<details>
<summary>Was passiert, wenn eine Regeldatei immer länger wird?</summary>

Sie geht komplett mit jeder Anfrage mit, auch wenn nur eine Farbe geändert wird. Einzelne Regeln gehen unter, Widersprüche fallen nicht auf.

</details>

- Dateien in `.github/instructions/` gelten nur für bestimmte Ordner.
- Das Feld `applyTo` legt fest, für welche.
- `AGENTS.md` behält, was immer gilt.

## Begriffe

| Begriff | Bedeutung |
| --- | --- |
| Frontmatter | Kopf einer Markdown-Datei zwischen zwei Zeilen `---`, enthält Einstellungen |
| `applyTo` | Einstellung: Muster der Dateien, für die die Regeln gelten |
| Glob-Muster | Schreibweise mit Platzhaltern: `*` für einen Namen, `**` für beliebig viele Ordner |
| Fixture | vorbereitete Testumgebung in `pytest`, hier `client` und `app` |

## Aufbau einer `.instructions.md`-Datei

Stand: 11/2026. Quelle: [Custom instructions](https://code.visualstudio.com/docs/agent-customization/custom-instructions)

```markdown
---
applyTo: "tests/**"
---

# Regeln für Tests

- Testnamen beschreiben das Verhalten auf Deutsch.
- Pro neue Route mindestens ein Normalfall und ein Fehlerfall.
```

Ort: `.github/instructions/`. Endung: `.instructions.md`. Ohne `applyTo` wirkt die Datei nicht automatisch.

| `applyTo` | Gilt für |
| --- | --- |
| `"tests/**"` | alle Dateien im Ordner `tests` |
| `"focuslist/templates/**"` | alle HTML-Vorlagen der FocusList |
| `"**/*.java"` | alle Java-Dateien in einem Java-Projekt |
| `"**/*Tests.cs"` | alle Testdateien in einem C#-Projekt |

## Wann welche Datei mitgeht

```mermaid
flowchart LR
    A["AGENTS.md"] -- "immer" --> K["Kontext"]
    T["tests.instructions.md"] -. "bei Testdateien" .-> K
    V["templates.instructions.md"] -. "bei Templates" .-> K
```

![Copilot-Chat: Auf einen Auftrag liest der Agent zuerst typescript.instructions.md und danach die Projektdateien](https://code.visualstudio.com/assets/updates/1_102/instructions-loading-on-demand.png)
_Quelle: VS Code Release Notes 1.102 (https://code.visualstudio.com/updates/v1_102), Microsoft, CC BY 3.0 US, abgerufen am 07.11.2026._

Der Chat zeigt, wann der Agent eine Regeldatei liest, hier eine für TypeScript.

Jede Regel steht an genau einer Stelle. Dieselbe Regel in zwei Dateien läuft irgendwann auseinander.

## Zwei wichtige Regeln der FocusList

Aus `templates.instructions.md`, gegen Mangel 1 der Status-quo-Liste:

```markdown
- Ausgabe immer über `{{ … }}` mit dem automatischen Escaping von Jinja2.
  Nie `|safe` oder `Markup` für Werte aus Formularen, URL-Parametern oder `data/tasks.json`.
```

Aus `tests.instructions.md`, damit Tests wirklich etwas prüfen:

```markdown
- Prüfen, was sichtbar ist: Statuscode, Redirect-Ziel, Text im HTML, JSON der API.
  Nicht nur `status_code == 200`.
```

## Typische Fehler

| Symptom | Ursache | Lösung |
| --- | --- | --- |
| Regeln greifen nie | Muster passt nicht, z. B. `"templates/**"` | Pfad ab dem Projektordner schreiben: `"focuslist/templates/**"` |
| Datei wird nicht erkannt | falsche Endung oder falscher Ordner | `.github/instructions/<name>.instructions.md` |
| Frontmatter erscheint als Text | `---` steht nicht in der ersten Zeile | Frontmatter ganz nach oben |

## Übung

**Dauer:** ca. 10 Minuten · **Start:** FocusList mit `AGENTS.md`, Vorlagen aus Lab 4.1 · **Referenz:** `project/focuslist/steps/m04/.github/instructions/`

1. Öffne `.github/instructions/tests.instructions.md` und ersetze beide Lücken: Muster und Pflichtfälle.
2. Öffne `templates.instructions.md` und ersetze beide Lücken: Muster und Sprache der Texte.
3. Öffne eine neue Sitzung, wähle **Agent** und sende: „Schreibe einen Test für das Erledigen einer Aufgabe.“
4. Vergleiche den neuen Test mit den Regeln: deutscher Name, Fixture `client`, mehr als der Statuscode geprüft.
5. Verwirf den Test mit **Undo**. Die Tests folgen geordnet in Modul 5.

**Checkpoint:** Beide Dateien sind ohne `LÜCKE`. Der Agent hat `tests.instructions.md` gelesen, und der Test trägt einen deutschen Namen.

<details>
<summary>Lösungsweg</summary>

| Datei | Lücke | Lösung |
| --- | --- | --- |
| `tests.instructions.md` | Muster | `"tests/**"` |
| `tests.instructions.md` | Pflichtfälle | ein Normalfall und ein Fehlerfall, z. B. unbekannte ID → 404 |
| `templates.instructions.md` | Muster | `"focuslist/templates/**"` |
| `templates.instructions.md` | Sprache | Sichtbare Texte auf Deutsch |

Schreibt der Agent auch einen Fehlerfall mit unbekannter Nummer, wird dieser Test auf v0 rot: v0 leitet still um statt 404 zu liefern. Das ist ein echter Fund, Lab 4.3 behebt ihn.

</details>

## Fazit

- `applyTo` bringt Regeln nur dann in den Kontext, wenn sie gebraucht werden.
- `AGENTS.md` bleibt kurz, Details liegen bei den Dateien, für die sie gelten.
