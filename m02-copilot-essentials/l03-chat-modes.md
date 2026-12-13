# Lab 2.3: Ask, Plan, Agent und Harnesses

**Leitfragen:**

<details>
<summary>Was gewinnt man, wenn vor dem Bauen ein Plan steht?</summary>

Falsche Annahmen werden sichtbar, bevor Code entsteht. Ein Plan ist in Sekunden korrigiert, eine Änderung über fünf Dateien nicht.

</details>

<details>
<summary>Warum kann dasselbe Modell in zwei Werkzeugen unterschiedlich gut arbeiten?</summary>

Das Modell erzeugt nur Text. Welche Dateien es sieht und welche Werkzeuge es nutzen darf, bestimmt die Software drumherum.

</details>

- Ask antwortet, Plan schreibt einen Umsetzungsplan, Agent ändert Dateien und führt Befehle aus.
- Der richtige Kontext entscheidet mehr als die Formulierung der Frage.
- Der Harness ist die Laufzeit um das Modell. Der Kurs nutzt den Copilot-Harness.

## Begriffe

| Begriff | Bedeutung |
| --- | --- |
| Kontext | alles, was mit der Anfrage an das Modell geht: Text, angehängte Dateien, Verlauf |
| Sitzung | ein Chat mit eigenem Verlauf; eine neue Sitzung beginnt ohne Vorwissen |
| Harness | Laufzeit um das Modell: bestimmt Werkzeuge, gelesene Dateien und Ort der Sitzung |

## Ask, Plan und Agent

Stand: 11/2026. Quelle: [Copilot Chat cheat sheet](https://docs.github.com/en/copilot/reference/chat-cheat-sheet)

| Modus | Tut | Ändert Dateien | Typischer Auftrag |
| --- | --- | --- | --- |
| **Ask** | erklärt und sucht im Projekt | nein | „Wo werden Aufgaben gespeichert?“ |
| **Plan** | untersucht das Projekt, schreibt Schritte auf | nein | „Plane ein Formular für neue Aufgaben.“ |
| **Agent** | ändert Dateien, führt Befehle aus, prüft | ja | „Setze diesen Plan um.“ |

![Eingabefeld der Chat-Ansicht mit markierten Auswahlfeldern: Agent, Modell „Auto“, Harness „Copilot“ und Freigabe-Stufe „Manual permissions“](https://code.visualstudio.com/assets/docs/agents/agents-quickstart/agent-session-editor-select-harness-role-2.png)
_Quelle: VS Code Docs, „Quickstart: Complete your first task with an agent“ (https://code.visualstudio.com/docs/agents/quickstart), Microsoft, CC BY 3.0 US, abgerufen am 07.11.2026._

Alle Einstellungen liegen im Eingabefeld: Modus, Modell, Harness und Freigaben. Chat öffnen: Ctrl+Alt+I, macOS Ctrl+Cmd+I.

## Dieselbe Frage in Ask und in Plan

Frage: „Wie ergänzt man ein Formular für neue Aufgaben?“

| | Ask | Plan |
| --- | --- | --- |
| Form | Erklärung mit Codebeispiel | nummerierte Schritte |
| Dateien | Template und Route | Route, Speicher, Template, Test |
| offene Fragen | keine | „Was passiert bei leerem Titel?“ |
| nächster Schritt | Code von Hand übernehmen | Plan prüfen, dann umsetzen lassen |

Gekürzter Plan für die FocusList:

1. `index.html`: Formular mit Feld `title` und Auswahl `priority`, Ziel `/tasks`.
2. `__init__.py`: Route `POST /tasks`, neue Aufgabe anlegen, zurück zur Liste.
3. `store.py`: Aufgabe mit `save_tasks()` speichern.
4. `tests/`: prüfen, dass die neue Aufgabe erscheint.
5. Offen: leerer Titel, erlaubte Prioritäten, Vergabe der Nummer.

![Ergebnis des Plan-Agents im Chat: nummerierte Schritte mit betroffenen Dateien, Abschnitt „Open Questions“ und die Schaltfläche „Start Implementation“](https://code.visualstudio.com/assets/updates/1_105/plan-agent-sample.png)
_Quelle: VS Code Release Notes 1.105 (https://code.visualstudio.com/updates/v1_105), Microsoft, CC BY 3.0 US, abgerufen am 07.11.2026._

Ansicht 2025: Erst „Start Implementation“ übergibt den Plan an den Agenten.

## Kontext anhängen

| Weg | Wann |
| --- | --- |
| „Add Context“ im Eingabefeld | Dateien oder Ordner gezielt auswählen |
| Datei aus dem Explorer ziehen | schnell eine einzelne Datei |
| Bild einfügen | Darstellungsfehler zeigen |

So viel Kontext wie nötig, so wenig wie möglich. Zu viel verdrängt Wichtiges aus dem Kontextfenster.

## Modell wählen

| Aufgabe | Modell |
| --- | --- |
| kurze Frage, kleine Änderung | schnelles, kleines Modell |
| Plan, Umbau, mehrere Dateien | stärkeres Modell |
| unsicher | Einstellung „Auto“ |

Welche Modelle zur Wahl stehen, hängt von Lizenz und Firmenvorgabe ab und ändert sich laufend.

## Harnesses: Copilot, Local, Claude, Codex

Das Modell ist der Motor, der Harness das Fahrzeug. Derselbe Motor fährt sich im Kleinwagen anders als im Transporter.

Stand: 13.12.2026. Quelle: [Agent harnesses](https://code.visualstudio.com/docs/agents/run/agent-harnesses), [Move from Local to Copilot](https://code.visualstudio.com/docs/agents/run/move-to-copilot)

| Harness | Wann |
| --- | --- |
| **Copilot** (Standard, im Kurs) | Alltag; Sitzung läuft weiter, auch wenn das Fenster zu ist |
| **Local** | nur noch für den Umstieg; laut Microsoft entfällt er bis Februar 2027 |
| **Claude** | Team nutzt Claude Code; liest `CLAUDE.md` |
| **Codex** | Team nutzt Codex; liest `AGENTS.md` |
| **Cloud** | lange Aufgaben auf GitHub, Ergebnis als Pull Request |

![Harness-Auswahl im Chat-Eingabefeld mit den Einträgen Local, Copilot, Cloud, Claude und Codex](https://code.visualstudio.com/assets/updates/1_142/harness-hover.webp)
_Quelle: VS Code Release Notes 1.142 (https://code.visualstudio.com/updates/v1_142), Microsoft, CC BY 3.0 US, abgerufen am 07.11.2026._

Viele Anleitungen im Netz beschreiben den Local-Harness. Deshalb fehlen im Kurs-Chat Befehle wie `/explain`, `/fix` oder `@terminal`:

| In der Anleitung steht | Im Copilot-Harness |
| --- | --- |
| `/explain` | in Ask fragen, Datei anhängen |
| `/fix`, `/tests` | Auftrag in Worten an Agent |
| `#file` | „Add Context“ |
| Prompt-Datei `.github/prompts/*.prompt.md` | Skill (Modul 5) |

## Fazit

- Ask zum Verstehen, Plan zum Festlegen, Agent zum Umsetzen.
- Ein Plan macht offene Fragen sichtbar, bevor sie Code werden.
- Passt eine Anleitung nicht: zuerst Datum und Harness prüfen.
