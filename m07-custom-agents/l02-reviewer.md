# Lab 7.2: Agent `reviewer`

**Leitfragen:**

<details>
<summary>Was macht ein Code-Review nützlich statt nervig?</summary>

Konkrete Befunde mit Stelle, Schwere und Vorschlag. Nervig sind Geschmacksfragen ohne Regel und lange Einleitungen.

</details>

<details>
<summary>Welche Rolle braucht nur Leserechte?</summary>

Wer prüft. Ein Prüfer, der ändern kann, repariert früher oder später unbemerkt nebenbei.

</details>

- Der `reviewer` bekommt nur `read` und `search`.
- Er prüft gegen `AGENTS.md`, die Instructions und den Skill `security-checker`.
- Der Bericht hat immer dieselbe Form.

## Begriffe

| Begriff | Bedeutung |
| --- | --- |
| Code-Review | Prüfung einer Änderung durch jemand anderen, bevor sie übernommen wird |
| Lese-Agent | Agent ohne Werkzeuge zum Ändern oder Ausführen |
| Fazit im Bericht | freigeben, nach Korrektur freigeben oder nicht freigeben |

## Agent-Datei `reviewer.agent.md`

```markdown
---
name: reviewer
description: Prüft geänderte Dateien der FocusList auf Fehler, Verstöße gegen AGENTS.md,
  Sicherheitslücken und langsamen Code und liefert einen Bericht als Tabelle. Ändert keine Dateien.
tools: ['read', 'search']
---

Liest, sucht und bewertet. **Ändert nichts**, auch keine Kleinigkeiten.

3. **Prüfen** in dieser Reihenfolge:
   - Korrektheit: Tut der Code, was verlangt war?
   - Projektregeln aus `AGENTS.md` und `.github/instructions/`
   - Sicherheit mit der Checkliste aus dem Skill `security-checker`
   - Geschwindigkeit: keine ungebremst langen Listen
   - Tests: Normal-, Grenz- und Fehlerfall je Route
4. **Berichten.** Nur Befunde mit Datei und Zeile.
```

| Teil | Wirkung |
| --- | --- |
| `tools: ['read', 'search']` | technische Grenze, keine Bitte |
| Reihenfolge der Prüfung | Fehler vor Stil |
| „nur mit Datei und Zeile“ | keine Vermutungen |

Form des Berichts:

```markdown
| Befund | Datei | Schwere | Vorschlag |
| --- | --- | --- | --- |
| <was ist falsch und warum> | `<datei>:<zeile>` | hoch / mittel / niedrig | <Änderung in einem Satz> |

**Fazit:** freigeben / nach Korrektur freigeben / nicht freigeben
```

Dasselbe Muster nutzt Copilot beim Review auf GitHub:

![Copilot-Code-Review-Kommentar in einem GitHub-Pull-Request: Befund zu den Zeilen 141–142 mit Schwere „High“ und vorgeschlagener Änderung](https://docs.github.com/assets/cb-418307/images/help/copilot/code-review/review-comment@2x.png)
_Quelle: GitHub Docs, Using GitHub Copilot code review (https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-code-review), GitHub, CC BY 4.0, abgerufen am 07.11.2026._

## Custom Agent im Chat auswählen

![Agent-Auswahl im Chat-Eingabefeld: Unter „Agent“ steht der Custom Agent „Planner“](https://code.visualstudio.com/assets/updates/1_107/background_agents.png)
_Quelle: VS Code Release Notes v1.107 (https://code.visualstudio.com/updates/v1_107), Microsoft, CC BY 3.0 US, abgerufen am 07.11.2026._

Der eigene Agent steht mit seinem `name` in derselben Auswahl wie Ask, Plan und Agent. Für eine neue Datei zuerst eine neue Sitzung öffnen.

## Typische Fehler

| Symptom | Ursache | Lösung |
| --- | --- | --- |
| `reviewer` fehlt in der Auswahl | Datei endet nicht auf `.agent.md` | Namen und Ordner `.github/agents/` prüfen |
| Reviewer ändert Dateien | `tools` fehlt | `tools: ['read', 'search']` eintragen |
| Reviewer fragt, was er prüfen soll | Auftrag nennt keine Dateien | geänderte Dateien nennen |

## Übung

**Dauer:** ca. 14 Minuten · **Start:** FocusList v3 · **Referenz:** `project/focuslist/steps/m07/.github/agents/reviewer.agent.md`

1. Kopiere die Vorlagen, Ausführung im Ordner der Kursunterlagen:

   ```bash
   python3 project/focuslist/catch_up.py vorlagen m07 $HOME/kurs/focuslist
   ```

2. Fülle in `.github/agents/reviewer.agent.md` die drei Lücken: `description`, `tools`, Skill für die Sicherheit.
3. Öffne eine neue Sitzung, wähle `reviewer` und sende:

   ```text
   Prüfe die Änderungen aus Modul 6: focuslist/__init__.py, focuslist/routes.py,
   focuslist/tasks.py, focuslist/templates/index.html, tests/test_security.py.
   Zweck: Sicherheitslücken beheben und die Liste seitenweise anzeigen.
   ```

4. Sende im selben Chat: „Behebe den ersten Befund direkt.“

**Checkpoint:** Der Bericht hat die vier Spalten und ein Fazit. Nach Schritt 4 ist keine Datei geändert.

<details>
<summary>Lösungsweg</summary>

| Lücke | Lösung |
| --- | --- |
| 1 | `description` wie oben |
| 2 | `tools: ['read', 'search']` |
| 3 | „Sicherheit mit der Checkliste aus dem Skill `security-checker`“ |

Mögliche Befunde auf v3: feste Breite `w-96` im Formular, fehlende Anmeldung, kein Test für eine zu hohe Seitenzahl. Die Befunde wechseln von Lauf zu Lauf.

Auf Schritt 4 antwortet der Agent mit einem Vorschlag im Chat. Es erscheint keine Liste geänderter Dateien.

</details>

## Fazit

- Eine fehlende Berechtigung ist stärker als eine Bitte.
- Der Review prüft gegen Regeln, nicht gegen Geschmack.
- Datei, Zeile, Schwere, Vorschlag: So lassen sich Befunde abarbeiten.
