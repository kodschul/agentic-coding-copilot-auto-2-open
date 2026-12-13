# Cheatsheet Modul 10: Spec-Driven Development und User Management

Stand: 12/2026 (OpenSpec 1.3.1)

## OpenSpec-Befehle

| Befehl | Wirkung |
| --- | --- |
| `openspec init --tools github-copilot` | Ordner `openspec/` und Skills anlegen |
| `openspec list` | laufende Changes |
| `openspec list --specs` | gültige Specs |
| `openspec show <name>` | Change anzeigen |
| `openspec validate <name> --strict` | Format prüfen |
| `openspec archive <name> -y` | Change abschließen, Spec übernehmen |
| `npx -y @fission-ai/openspec@1.3.1 …` | Ersatz ohne Installation |

## Ablauf eines Features

1. `propose`: Spec und Plan vorschlagen lassen, kein Code.
2. Spec lesen, ergänzen, freigeben.
3. `feature-lead` baut einen lauffähigen Teil nach `tasks.md`.
4. `reviewer`, `gate.py`, E2E-Test.
5. `release` auf Staging, danach `archive`.

## Anforderung schreiben

```markdown
### Requirement: <Name>
Das System SHALL …

#### Scenario: <Situation>
- **WHEN** …
- **THEN** …
```

## Anmeldung und Rollen

| Thema | Regel |
| --- | --- |
| Passwort | nur Hash, `generate_password_hash()` |
| Prüfung | `check_password_hash()` |
| Seiten | alle gesperrt, Ausnahmen in `auth.PUBLIC` |
| Rolle | bei jeder Anfrage im Server prüfen |
| Fehlermeldung | gleich bei falschem Namen und falschem Passwort |
| 401 / 403 | nicht angemeldet / nicht erlaubt |
| erster Admin | `flask --app focuslist create-user anna --role admin` |
