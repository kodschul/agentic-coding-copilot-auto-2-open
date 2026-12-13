# Lab 5.1: Aufbau eines Skills

**Leitfragen:**

<details>
<summary>Welche Aufgaben erledigt man im Projekt jede Woche auf dieselbe Art?</summary>

Tests für neuen Code schreiben, Sicherheit vor der Übergabe prüfen, Änderungen beschreiben. Für solche Abläufe lohnt sich eine feste Anleitung.

</details>

<details>
<summary>Warum nicht alles in eine einzige Regeldatei schreiben?</summary>

Die Regeldatei geht bei jeder Anfrage mit. Eine lange Testanleitung belegt dann auch Platz, wenn nur eine Farbe geändert wird.

</details>

- Ein Skill ist ein Ordner mit einer Anleitung für eine wiederkehrende Aufgabe.
- Der Agent liest ihn erst, wenn er gebraucht wird.
- Regeln gehören in `AGENTS.md`, Abläufe in Skills.

## Begriffe

| Begriff | Bedeutung |
| --- | --- |
| Skill | Anleitung für eine Aufgabe, wie eine Rezeptkarte |
| `SKILL.md` | Pflichtdatei eines Skills: Frontmatter plus Schritte |
| `description` | ein Satz im Frontmatter: was der Skill tut und wann er passt |
| Zusatzdatei | Vorlage, Checkliste oder Skript im selben Ordner |

## Instructions und Skill im Vergleich

| | Instructions | Skill |
| --- | --- | --- |
| Bild | Hausordnung an der Wand | Rezeptkarte im Kasten |
| Frage | Was gilt immer? | Wie erledigt man diese Aufgabe? |
| Geladen | bei jeder Anfrage | nur bei Bedarf |
| Datei | `AGENTS.md` | `.github/skills/<name>/SKILL.md` |
| Beispiel | „Tests mit `pytest`.“ | „Lücken finden, Fälle ableiten, Test schreiben, ausführen“ |

## Ordner und `SKILL.md`

```text
.github/skills/
└── test-writer/              # Ordnername = name
    ├── SKILL.md              # Pflicht
    └── test-template.py      # optional: Vorlage
```

Kleinste gültige Datei:

```markdown
---
name: test-writer
description: Schreibt pytest-Tests und führt sie aus. Verwenden, wenn Tests fehlen oder rot sind.
---

1. Code lesen
2. Fälle ableiten
3. Test nach [Vorlage](./test-template.py) schreiben
4. Ausführen
```

Stand: 11/2026. Quelle: [Agent skills](https://code.visualstudio.com/docs/agent-customization/agent-skills)

| Feld | Pflicht | Regel |
| --- | --- | --- |
| `name` | ja | Kleinbuchstaben, Ziffern, Bindestrich; gleich dem Ordnernamen |
| `description` | ja | sagt **was** und **wann** |
| `argument-hint` | nein | Hinweis im Eingabefeld, z. B. `"[Route oder Datei]"` |

## Aufruf eines Skills

```mermaid
flowchart LR
    A["Anfrage"] --> B{"/test-writer<br/>getippt?"}
    B -- "ja" --> L["SKILL.md lesen"]
    B -- "nein" --> D{"description<br/>passt?"}
    D -- "ja" --> L
    D -- "nein" --> N["ohne Skill arbeiten"]
```

| Weg | Beispiel |
| --- | --- |
| direkt | `/test-writer GET /api/tasks` |
| automatisch | „Schreib Tests für das Löschen.“ |

![Chat in VS Code: Auf die Frage nach Playwright-Tests erkennt der Agent den passenden Skill „webapp-testing“ und liest dessen SKILL.md, bevor er antwortet](https://code.visualstudio.com/assets/updates/1_107/use-claude-skills.png)
_Quelle: VS Code Release Notes 1.107 (https://code.visualstudio.com/updates/v1_107), Microsoft, CC BY 3.0 US, abgerufen am 07.11.2026._

## Skills in anderen Werkzeugen

Anthropic hat das Format im Oktober 2025 eingeführt, seit Dezember 2025 ist es ein offener Standard ([agentskills.io](https://agentskills.io)). Der Inhalt bleibt gleich, nur der Ordner wechselt:

| Werkzeug | Ordner im Projekt |
| --- | --- |
| GitHub Copilot | `.github/skills/<name>/` |
| Claude Code | `.claude/skills/<name>/` |
| OpenAI Codex | `.agents/skills/<name>/` |

![VS Code, Fenster „Customizations“, Bereich Skills: Gruppen User und Workspace mit Plus-Buttons und Workspace-Skills mit ihren Pfaden](https://code.visualstudio.com/assets/docs/agent-customization/customization/create-skill.png)
_Quelle: VS Code Docs, Agent skills (https://code.visualstudio.com/docs/agent-customization/agent-skills), Microsoft, CC BY 3.0 US, abgerufen am 07.11.2026._

JetBrains: Zahnrad im Copilot-Chat → **Customizations** (Vorschau, Stand 12/2026).

## Fazit

- Regel oder Ablauf? Regeln in die Instructions, Abläufe in einen Skill.
- Die `description` entscheidet, ob der Agent den Skill findet.
