<div align="center">

<img src="assets/kodschul-logo.png" alt="Kodschul" width="220" />

# KI-gestützte Softwareentwicklung mit GitHub Copilot und autonomen Agenten

2-Tage-Workshop · Python mit Flask · Deutsch

**Mit einem Agenten-Team eine Web-App bauen, testen, absichern und ausliefern**

</div>

---

[Worum es geht](#worum-es-geht) · [Start](#start) · [Tag 1](#tag-1) · [Tag 2](#tag-2) · [Hilfe](#hilfe)

## Worum es geht

- Ein KI-Agent schreibt in Minuten Code, für den früher Stunden nötig waren.
- Ob dieser Code sicher, schnell und wartbar ist, hängt von Regeln, Rollen und automatischen Prüfungen im Projekt ab.
- Der Workshop baut genau diese Teile Schritt für Schritt auf, an einem einzigen Projekt: der Web-App FocusList.
- Ergebnis: eine getestete App mit REST-API, Anmeldung und Auslieferung auf eine Staging-Umgebung, dazu wiederverwendbare Dateien für eigene Projekte.

| | |
| --- | --- |
| **Für** | Softwareentwicklung, Tech Leads, Software-Architektur |
| **Vorkenntnisse** | zwei Jahre Programmiererfahrung, z. B. in Java, C# oder Python; Grundlagen Git und DevOps |
| **Werkzeuge** | VS Code mit GitHub Copilot, Python, Node.js; für ein Lab Java und PowerShell |
| **Projekt** | FocusList, Web-App für Aufgaben (Flask, Tailwind CSS, pytest) |
| **Material** | eine Seite pro Lab, Cheatsheet pro Modul, fertiger Projektstand für jedes Modul |

## Start

1. Rechner einrichten: [Setup und Installation](00-setup-and-installation.md)
2. Ziele und Tagesablauf lesen: [Kursüberblick](m00-overview/overview.md)
3. Startprojekt erzeugen, im Ordner dieser Unterlagen (Windows: `python`):

```bash
python3 project/focuslist/catch_up.py m02 $HOME/kurs/focuslist
```

## Tag 1

| Modul | Kernthemen | Ergebnis |
| --- | --- | --- |
| 1 [KI-Grundlagen für die Softwareentwicklung](m01-ai-foundations/l01-llm-agent-loop.md) | LLM, Agenten-Loop, Werkzeuge, sechs Bausteine | Landkarte der Themen |
| 2 [GitHub Copilot einrichten und steuern](m02-copilot-essentials/l01-project-setup.md) | VS Code und JetBrains, Workspace, Ask, Plan, Agent, Freigaben | FocusList läuft |
| 3 [Prompt-Engineering und Vibecoding](m03-coding-approaches/l01-comparison.md) | CRUD und Boilerplate per Prompt, API-Client, Mängel erkennen | v0: Prototyp |
| 4 [Instructions und Architektur](m04-instructions/l01-project-instructions.md) | `AGENTS.md`, Architektur-Prompt, Multi-File-Editing | v1: klare Schichten |
| 5 [Skills, Tests und REST-Service](m05-skills-testing/l01-skill-basics.md) | `test-writer`, Coverage, C# nach Java, JUnit, Pester, REST-Service | v2: getestete API |

## Tag 2

| Modul | Kernthemen | Ergebnis |
| --- | --- | --- |
| 6 [Security und Performance](m06-security-gates/l01-scanners.md) | SAST, DAST, OWASP Top 10, Antwortzeiten messen | v3: sicherer und schneller |
| 7 [Agenten-Team bis zum Deploy](m07-custom-agents/l01-agent-basics.md) | Rollen für Code, Test, Review und Release | v4: läuft auf Staging |
| 8 [Hooks, Quality Gate und Browser](m08-hooks-mcp/l01-hooks-gate.md) | automatische Prüfungen, MCP, E2E-Test | v5: geprüft nach jeder Runde |
| 9 [Pipeline und DORA-Metriken](m09-pipeline-dora/l01-ci-pipeline.md) | GitHub Actions, Cache, Change Failure Rate | v6: Pipeline und Kennzahlen |
| 10 [Spec und User Management](m10-user-management/l01-spec-first.md) | OpenSpec, Anmeldung, Rollen, Agenten-Team | v7: fertige App |
| 11 [Abschluss](m11-wrap-up/l01-recap.md) | Rückblick, Einstieg ins eigene Projekt | eigener Einstiegsplan |

- Jedes Lab ist eine Seite: Leitfragen, Kerninhalt, Übung mit Lösungsweg.
- Cheatsheets liegen im jeweiligen Modulordner.
- Alle Labs mit Dauer: [Module und Labs](m00-overview/topics.md).

## Hilfe

- **Projektstand wiederherstellen:** fertigen Stand für den Beginn eines Moduls in einen neuen Ordner erzeugen, z. B. für Modul 6. Danach „Start“ in der `README.md` des neuen Ordners.

  ```bash
  python3 project/focuslist/catch_up.py m06 $HOME/kurs/focuslist-m06
  ```

- **Lösungen vergleichen:** jede Übung nennt ihre Referenz, die Dateien liegen im [Projektordner](project/README.md).
- **Nachschlagen:** [Glossar](m00-overview/glossary.md) · [FAQ](m00-overview/faq.md) · [Best Practices](m00-overview/best-practices.md)

---

<div align="center">

<sub>© Nextise GmbH · <a href="https://www.kodschul.com">kodschul.com</a> · Kompetenz aufbauen – von der sicheren KI-Anwendung bis zur modernen IT-Basis</sub>

</div>
