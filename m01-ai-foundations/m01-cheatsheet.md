# Cheatsheet Modul 1: KI-Grundlagen

Stand: 11/2026

## Grundbegriffe

| Begriff | Kurz |
| --- | --- |
| LLM | sagt das nächste Token vorher |
| Token | Textstück, mit dem das Modell rechnet |
| Kontextfenster | was das Modell gleichzeitig sieht |
| Halluzination | überzeugend falsche Ausgabe |
| Agent | LLM in einer Schleife mit Werkzeugen |

## Agenten-Loop

| Schritt | Wer | Beispiel |
| --- | --- | --- |
| Ziel und Grenzen | Mensch | „Leere Titel ablehnen, keine neuen Pakete“ |
| Planen | Agent | betroffene Dateien finden |
| Werkzeug nutzen | Agent | Datei ändern, Befehl ausführen |
| Ergebnis prüfen | Agent | Tests, Fehlermeldungen |
| Abnehmen | Mensch | Änderung lesen, testen, übernehmen |

## Typische Fehler in KI-Code

| Fehler | Erkennen durch |
| --- | --- |
| erfundene Funktion oder erfundenes Paket | ausführen, Doku |
| veraltete Funktion | Warnung beim Ausführen, Doku der Version |
| falscher Grenzfall | Test mit Grenzwerten |
| passt nicht zum Projekt | Code lesen |

## Sechs Bausteine in Copilot

| Baustein | Frage | Datei |
| --- | --- | --- |
| Instructions | Was immer wissen? | `AGENTS.md`, `.github/instructions/*.instructions.md` |
| Skill | Wie wiederkehrend erledigen? | `.github/skills/<name>/SKILL.md` |
| Custom Agent | Wer darf was? | `.github/agents/<name>.agent.md` |
| Hook | Was immer, was nie? | `.github/hooks/*.json` |
| MCP | Welche Werkzeuge fehlen? | `.mcp.json` |
| Spec | Was genau bauen? | `openspec/` |
