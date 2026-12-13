# Lab 7.3: Feature „Aufgabe bearbeiten“ mit dem Agenten-Team

**Leitfragen:**

<details>
<summary>In welcher Reihenfolge arbeitet ein Team an einem Feature?</summary>

Verstehen, planen, bauen, testen, prüfen, nachbessern, übergeben. Wer früher prüft, muss weniger zurückbauen.

</details>

<details>
<summary>Wann ist ein ganzes Team für eine Änderung zu viel?</summary>

Bei Kleinigkeiten wie einem Text oder einer Farbe. Die Abstimmung dauert dann länger als die Arbeit.

</details>

- `feature-lead` plant und baut. `tester` und `reviewer` arbeiten als Subagents.
- Die Qualität hängt am Auftrag, den jeder Subagent bekommt.
- Am Ende entscheidet ein Mensch: Diff lesen, Browser prüfen, Keep.

## Begriffe

| Begriff | Bedeutung |
| --- | --- |
| Orchestrierung | Aufgaben auf mehrere Agenten verteilen und Ergebnisse zusammenführen |
| Übergabe | Abschlussbericht mit Dateien, Tests und offenen Befunden |
| Akzeptanzkriterium | prüfbare Aussage, die am Ende stimmen muss |

## Ablauf des Agenten-Teams

![Sequenzdiagramm: Ein Conductor-Agent holt nacheinander Planning, Implement und Review dazu, mit einer Schleife je Phase und Freigabe durch den Menschen](https://code.visualstudio.com/assets/updates/1_109/agent-orchestration-diagram.png)
_Quelle: VS Code Release Notes v1.109 (https://code.visualstudio.com/updates/v1_109), Microsoft, CC BY 3.0 US, abgerufen am 07.11.2026._

| Schritt | Wer | Ergebnis |
| --- | --- | --- |
| 1. Verstehen, planen | `feature-lead` | Aufgabenliste |
| 2. Bauen | `feature-lead` | Code, alte Tests grün |
| 3. Testen | `tester` | neue Tests, Bericht |
| 4. Prüfen | `reviewer` | Befunde |
| 5. Nachbessern | `feature-lead` | höchstens zwei Runden |
| 6. Übergeben | `feature-lead` | Bericht |
| 7. Entscheiden | Mensch | Keep oder Undo |

## Agent-Datei `feature-lead.agent.md`

```markdown
---
name: feature-lead
description: Setzt ein Feature der FocusList vollständig um. …
tools: ['read', 'search', 'edit', 'execute', 'agent', 'todo']
---

4. **Tests.** Agent **tester** als Subagent starten. Mitgeben: Feature, Routen, Dateien, Kriterien.
5. **Review.** Agent **reviewer** als Subagent starten. Mitgeben: geänderte Dateien und Zweck.
6. **Befunde abarbeiten.** Hoch und mittel beheben, niedrig nach Aufwand. Höchstens zwei Review-Runden.

## Grenzen
- Tests nicht selbst schreiben oder abschwächen.
- Nicht behobene Befunde stehen mit Begründung im Bericht.
```

- Das Werkzeug `agent` erlaubt das Starten von Subagents.
- Im Copilot-Harness stehen die Namen der Subagents im Text. Das Feld `agents:` aus älteren Anleitungen gilt nur für den Local-Harness.
- „Höchstens zwei Runden“ verhindert, dass sich das Team endlos selbst verbessert.

## Befunde des `reviewer` im Referenzlauf

| Befund | Datei | Schwere | Erledigt |
| --- | --- | --- | --- |
| Speichern setzte `done` auf `false`. Eine erledigte Aufgabe war nach dem Bearbeiten wieder offen. | `routes.py` | hoch | ja, mit Test |
| Unbekannte Nummer lieferte 400 statt 404. | `routes.py` | mittel | ja, mit Test |
| Eingabefeld ist breiter als ein Handy-Bildschirm. | `edit.html`, `index.html` | mittel | nein: eigener Schritt |
| Namen der Prioritäten stehen in zwei Templates. | `edit.html`, `index.html` | niedrig | nein: später zusammenlegen |

Der erste Befund ist typisch: Alle Tests waren grün, weil niemand eine erledigte Aufgabe bearbeitet hatte.

## Kosten eines Agenten-Teams

| Aufgabe | Einsatz |
| --- | --- |
| Text oder Farbe ändern | Agent allein |
| Fehler mit klarer Ursache | Agent allein, danach `reviewer` |
| Feature über mehrere Dateien | ganzes Team |

Jeder Subagent ist eine eigene Sitzung mit eigenem Verbrauch. Ein Team braucht ein Vielfaches einer Einzelanfrage.

## Typische Fehler

| Symptom | Ursache | Lösung |
| --- | --- | --- |
| kein Subagent startet | `agent` fehlt in `tools` | ergänzen, neue Sitzung öffnen |
| falscher oder kein Agent gefunden | Name weicht ab | exakt wie in `name:` schreiben |
| `feature-lead` schreibt die Tests selbst | Grenze fehlt | „Tests nicht selbst schreiben“ ergänzen |
| Runde dauert sehr lange | Freigabe wartet | Chat nach offenen Freigaben durchsehen |

## Übung

**Dauer:** ca. 30 Minuten · **Start:** FocusList v3 mit `reviewer` · **Referenz:** `project/focuslist/steps/m07/`

1. Fülle die Lücken in `tester.agent.md` (`tools`, erlaubter Ordner) und `feature-lead.agent.md` (fehlendes Werkzeug, Auftrag an `tester`, Auftrag an `reviewer`).
2. Öffne eine neue Sitzung, wähle `feature-lead` und sende:

   ```text
   Neues Feature „Aufgabe bearbeiten“:
   - Jede Aufgabe bekommt einen Link „Bearbeiten“.
   - GET /tasks/<id>/edit zeigt ein Formular mit Titel und Priorität, vorausgefüllt.
   - POST /tasks/<id>/edit speichert nach denselben Regeln wie beim Anlegen,
     sonst 400 mit Meldung im Formular.
   - Der Status „erledigt“ bleibt beim Bearbeiten unverändert.
   - Unbekannte ID liefert 404, bei GET und POST.
   Speichere den Review-Bericht als docs/review-edit-task.md.
   ```

3. Lies jede Freigabe, auch die der Subagents.
4. Baue das CSS, bearbeite im Browser eine offene und eine erledigte Aufgabe und speichere einmal einen Titel aus Leerzeichen.
5. Führe `python -m pytest` aus und nimm die Änderungen mit **Keep** an.

**Checkpoint nach 20 Minuten:** Der Chat zeigt mindestens einen gestarteten Subagent. **Am Ende:** „Bearbeiten“ funktioniert, alle Tests sind grün, der Review-Bericht liegt in `docs/`.

![FocusList: Seite „Aufgabe bearbeiten“ mit dem Titel „Tailwind ausprobieren“, Priorität „mittel“ und den Buttons „Speichern“ und „Abbrechen“](../assets/images/m07/edit.png)
_Quelle: eigener Screenshot, FocusList v4, 13.12.2026._

<details>
<summary>Lösungsweg</summary>

| Datei | Lücke | Lösung |
| --- | --- | --- |
| `tester` | `tools` | `['read', 'search', 'edit', 'execute']` |
| `tester` | Grenze | „Schreibt nur unter `tests/`. Produktcode wird gelesen, nie geändert.“ |
| `feature-lead` | Werkzeug | `'agent'` |
| `feature-lead` | Schritt 4 und 5 | wie oben unter „Agent-Datei“ |

Der Status bleibt erhalten, weil nur die genannten Felder geändert werden:

```python
service.update_task(data_path(), task_id, title=title, priority=priority)
```

Erwartete Tests der Referenz: `62 passed`, davon 11 neu in `tests/test_edit.py`.

Startet kein Subagent: `tester` und `reviewer` nacheinander von Hand auswählen und denselben Auftrag geben. Das Ergebnis ist gleich, nur die Kette fehlt.

</details>

## Fazit

- Bauen, testen und prüfen liegen in getrennten Händen.
- Ein vollständiger Auftrag ist die halbe Qualität eines Subagents.
- Die letzte Entscheidung trifft ein Mensch.
