# Agentic Coding mit GitHub Copilot

## Die Entwicklung von Agentic Coding

| Jahr | Stufe |
| --- | --- |
| 2021 | **Vorschlag:** Copilot ergänzt Code im Editor |
| 2023 | **Chat:** Frage stellen, Code bekommen |
| 2025 | **Agent:** liest, ändert und testet selbst |

- KI erledigt heute ganze Aufgaben, nicht nur Zeilen
- Schneller Code ist noch kein guter Code
- **Der Agent ist so gut wie das, was im Repo steht.** Repo heißt: der Ordner mit allen Dateien eines Projekts

Details: [Lab 1.1](../m01-ai-foundations/l01-llm-agent-loop.md)

## Was ist Agentic Coding?

- Ein KI-Agent erledigt eine Programmieraufgabe in Schritten
- Schleife: **planen → Werkzeug nutzen → prüfen → wiederholen**
- Mensch: Ziel vorgeben, Grenzen setzen, Ergebnis abnehmen

<img src="https://code.visualstudio.com/assets/docs/agents/concepts/agent-loop.png" alt="Agent-Loop: Prompt, dann Understand, Act und Validate mit Rücksprung „iterate“, am Ende Result" width="600">

_Quelle: VS Code Docs, Agents (https://code.visualstudio.com/docs/agents/concepts/agents), Microsoft, CC BY 3.0 US, abgerufen am 07.11.2026._

## Warum Agentic Coding?

| | Vorschlag | Chat | Agent |
| --- | --- | --- | --- |
| Wer handelt | Mensch | Mensch | KI in Schritten |
| KI sieht | aktuelle Datei | Frage und Anhang | Projekt, Terminal |
| Prüfung | jede Zeile lesen | selbst testen | Änderungen abnehmen |

## Sechs Bausteine für Agenten

| Baustein | Frage | Modul |
| --- | --- | --- |
| Instructions | Was muss der Agent immer wissen? | 4 |
| Skill | Wie geht eine wiederkehrende Aufgabe? | 5, 6 |
| Custom Agent | Wer darf was? | 7 |
| Hook | Was passiert immer, was nie? | 8 |
| MCP | Welche Werkzeuge fehlen? | 8 |
| Spec | Was genau soll entstehen? | 10 |

Details: [Lab 1.2](../m01-ai-foundations/l02-ecosystem.md)

## FocusList: ein Projekt über beide Tage

- Web-App für Aufgaben in Python
- Jedes Modul baut auf dem vorigen auf
- Am Ende: getestet, abgesichert, mit Anmeldung, auf Staging (Probebühne) ausgeliefert

![FocusList v7 im Browser: angemeldete Benutzerin anna, Link „Benutzer“, Formular, Filter und drei Aufgaben](../assets/images/m10/v7-browser.png)
_Quelle: eigener Screenshot, FocusList v7, 13.12.2026._

## Ziele nach zwei Tagen

- Copilot als Agent sicher steuern
- Tests, REST-Service und Dokumentation erzeugen lassen
- KI-Code auf Sicherheit und Tempo prüfen
- Ein Agenten-Team für Bauen, Testen, Prüfen und Ausliefern einsetzen
- Auslieferung mit DORA-Metriken (fünf Kennzahlen) messen

## Tagesablauf

| Zeit | Tag 1 | Stand |
| --- | --- | --- |
| 09:00 | Auftakt | |
| 09:20 | **Modul 1** KI-Grundlagen | |
| 09:55 | **Modul 2** Copilot einrichten und steuern | `start` |
| 11:20 | **Modul 3** Prompt-Engineering und Vibecoding | v0 |
| 13:25 | **Modul 4** Instructions und Architektur | v1 |
| 14:35 | **Modul 5** Skills, Tests, REST-Service | v2 |
| 16:50 | Tagesabschluss | |

| Zeit | Tag 2 | Stand |
| --- | --- | --- |
| 09:00 | Rückblick | |
| 09:10 | **Modul 6** Security und Performance | v3 |
| 10:45 | **Modul 7** Agenten-Team bis zum Deploy | v4 |
| 13:15 | **Modul 8** Hooks, Quality Gate, Browser | v5 |
| 14:15 | **Modul 9** Pipeline und DORA-Metriken | v6 |
| 14:55 | **Modul 10** Spec und User Management | v7 |
| 16:45 | **Modul 11** Abschluss | |

Pausen: 10:30–10:45, 12:15–13:15, 14:45–14:55, nachmittags noch einmal 10 Minuten.

## Arbeitsweise im Kurs

- Eine Seite pro Lab, ein Cheatsheet pro Modul
- Jede Änderung lesen, dann **Keep** oder **Undo**
- Hängen geblieben: fertigen Stand holen und weitermachen

```bash
python3 project/focuslist/catch_up.py m06 $HOME/kurs/focuslist-m06
```

## Voraussetzungen

- Programmiererfahrung, z. B. in Java, C# oder Python
- VS Code mit Copilot-Lizenz, Python, Node.js
- Eingerichteter Rechner: [Setup](../00-setup-and-installation.md)
