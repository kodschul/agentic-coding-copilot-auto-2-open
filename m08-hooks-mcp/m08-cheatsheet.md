# Cheatsheet Modul 8: Hooks, MCP und E2E-Tests

Stand: 12/2026

## Hook-Datei

| Teil | Wert |
| --- | --- |
| Ort | `.github/hooks/<name>.json` |
| Ereignisse | `preToolUse`, `postToolUse`, `agentStop`, `sessionStart` |
| `bash` / `powershell` | Befehl für macOS und Linux / Windows |
| `timeoutSec` | Zeitlimit, Standard 30 |
| geladen? | `/hooks` im Chat, neue Sitzung nötig |

## Antworten eines Hooks

| Antwort | Wirkung |
| --- | --- |
| `{}` | keine Entscheidung |
| `{"permissionDecision": "deny", "permissionDecisionReason": "…"}` | `preToolUse`: Aufruf abgelehnt |
| `{"decision": "block", "reason": "…"}` | `agentStop`: weitere Runde mit `reason` als Auftrag |

## Befehle

| Befehl | Wirkung |
| --- | --- |
| `python tools/gate.py` | Quality Gate: Tests, Coverage ab 90 %, Scan |
| `echo '{"toolName":"view","toolArgs":{"path":".env"}}' \| python3 .github/hooks/guard.py` | `guard` ohne Agent testen |
| `python -m playwright install chromium` | Browser für Tests, einmalig |
| `python -m pytest e2e` | E2E-Tests |
| `python -m pytest e2e --headed` | E2E-Tests mit sichtbarem Browser |

## MCP-Server einbinden

1. Hersteller prüfen.
2. In `.mcp.json` unter `mcpServers` eintragen, ohne Zugangsdaten.
3. Starten: Befehlspalette → **MCP: List Servers**.
4. Freigaben lesen.

## Instruction, Skill, Agent, Hook, MCP

| Baustein | Aufgabe |
| --- | --- |
| Instruction | Regel, die immer gilt |
| Skill | Ablauf bei Bedarf |
| Custom Agent | Rolle mit Rechten |
| Hook | erzwungene Prüfung |
| MCP | zusätzliches Werkzeug |
