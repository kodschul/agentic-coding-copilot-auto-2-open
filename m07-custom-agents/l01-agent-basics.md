# Lab 7.1: Custom Agents und Subagents

**Leitfragen:**

<details>
<summary>Warum prüft im Team nicht dieselbe Person den eigenen Code?</summary>

Wer den Code geschrieben hat, kennt die eigene Absicht und liest über Lücken hinweg. Eine zweite Person sieht nur, was wirklich dasteht.

</details>

<details>
<summary>Was geht verloren, wenn ein Chat stundenlang alles macht?</summary>

Der Überblick: Das Kontextfenster füllt sich mit alten Versuchen, frühe Anweisungen geraten aus dem Blick, und niemand prüft unabhängig.

</details>

- Ein Custom Agent ist eine Rolle mit Auftrag und erlaubten Werkzeugen.
- Ein Subagent erledigt eine Teilaufgabe mit frischem Kontext und meldet nur das Ergebnis.
- Vier Rollen bilden die Kette vom Feature bis zum Deploy.

## Begriffe

| Begriff | Bedeutung |
| --- | --- |
| Custom Agent | selbst definierte Rolle, gespeichert als `.github/agents/<name>.agent.md` |
| `tools` | Liste der erlaubten Werkzeuge; was fehlt, kann der Agent nicht |
| Subagent | Agent, den ein anderer Agent für eine Teilaufgabe startet |
| Meta-Agent | Agent, der andere Agenten steuert, hier `feature-lead` |
| Deploy | Ausliefern: die neue Version dort starten, wo sie genutzt wird |

## Regel, Ablauf und Rolle

| Baustein | Frage | Beispiel |
| --- | --- | --- |
| Instructions | Was gilt immer? | „Routen rufen nur den Service auf.“ |
| Skill | Wie geht diese Aufgabe? | `test-writer` |
| Custom Agent | Wer darf was? | `reviewer` liest nur |

## Aufbau einer Agent-Datei

```markdown
---
name: reviewer
description: Prüft geänderte Dateien und liefert einen Bericht. Ändert keine Dateien.
tools: ['read', 'search']
---

# Rolle: Reviewer

Auftrag, Ablauf, Grenzen und Form des Berichts …
```

![Customizations-Editor in VS Code, Bereich Agents: „Ask“ unter User und „Code Reviewer Agent“ (.github/agents/code-reviewer.agent.md) unter Workspace](https://code.visualstudio.com/assets/docs/agent-customization/customization/create-custom-agent-2.png)
_Quelle: VS Code Docs, Custom agents (https://code.visualstudio.com/docs/agent-customization/custom-agents), Microsoft, CC BY 3.0 US, abgerufen am 07.11.2026._

Stand: 13.12.2026. Quelle: [Custom agent file reference](https://code.visualstudio.com/docs/agents/reference/custom-agent-file-reference)

| Werkzeug | Erlaubt |
| --- | --- |
| `read` | Dateien lesen |
| `search` | im Projekt suchen |
| `edit` | Dateien anlegen und ändern |
| `execute` | Befehle im Terminal ausführen |
| `agent` | andere Agenten starten |
| `todo` | Aufgabenliste führen |

## Kette Code, Test, Review, Deploy

```mermaid
flowchart LR
    M["Mensch"] -- "Feature" --> FL["feature-lead<br/>plant und baut"]
    FL -- "Auftrag" --> T["tester"]
    T -- "Bericht" --> FL
    FL -- "Auftrag" --> R["reviewer"]
    R -- "Befunde" --> FL
    FL -- "Übergabe" --> M
    M -- "Freigabe" --> RE["release<br/>Deploy"]
```

Ein Subagent kennt nur seinen Auftrag, nicht den bisherigen Chat. Dadurch urteilt der `reviewer` unvoreingenommen. Dafür muss der Auftrag alles Nötige enthalten.

![Chat in VS Code: Der Subagent „Analyze app structure for auth“ liest nacheinander layout.tsx, page.tsx und globals.css](https://code.visualstudio.com/assets/blogs/2025/11/03/subagent-in-progress.webp)
_Quelle: VS Code Blog, A unified agent experience (https://code.visualstudio.com/blogs/2025/11/03/unified-agent-experience), Microsoft, CC BY 3.0 US, abgerufen am 07.11.2026._

## Rechte der vier Rollen

| Recht | `feature-lead` | `tester` | `reviewer` | `release` |
| --- | --- | --- | --- | --- |
| lesen, suchen | ja | ja | ja | ja |
| Produktcode ändern | ja | nein* | nein | nein |
| Tests schreiben | nein* | ja | nein | nein |
| Terminal | ja | nur Tests* | nein | nur drei Befehle* |
| Agenten starten | ja | nein | nein | nein |

\* steht als Regel im Auftrag. `tools` begrenzt Werkzeuge, nicht Ordner oder einzelne Befehle. Nur beim `reviewer` hält die Grenze technisch: Ohne `edit` und `execute` kann er nichts ändern.

JetBrains: Custom Agents und Subagents sind dort eine Vorschau (Stand 12/2026).

## Fazit

- Instructions regeln, Skills beschreiben, Custom Agents verteilen Rechte.
- Frischer Kontext macht die Prüfung unabhängig.
- So wenig Werkzeuge wie möglich pro Rolle.
