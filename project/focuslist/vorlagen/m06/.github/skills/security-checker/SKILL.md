---
name: security-checker
description: LÜCKE 1 - Was prüft der Skill, was liefert er, was ändert er nicht, wann wird er geladen?
argument-hint: "[Datei, Ordner oder leer für das ganze Projekt]"
---

# Skill: security-checker

Findet Sicherheitsprobleme und berichtet sie. **Ändert keine Datei.**

## Schritte

1. **Umfang klären.** Ohne Argument: `focuslist/` und die Python-Dateien im Projektordner.
2. **Checkliste abarbeiten.** Jeden Punkt aus [checklist.md](./checklist.md) im Code nachsehen, nicht aus dem Gedächtnis urteilen.
3. **Befunde belegen.** Datei und Zeile nennen, dazu in einem Satz, wie ein Angriff aussieht.
4. **Schwere festlegen.**
   - LÜCKE 2: Bedeutung von hoch, mittel und niedrig
5. **Bericht ausgeben.** Werte von Secrets nie ausgeben, nur die Fundstelle.

## Bericht

```markdown
# Sicherheitsbericht FocusList

| Befund | OWASP | Datei | Schwere | Status |
| --- | --- | --- | --- | --- |
| <was und warum> | <A01 … A10> | `<datei>:<zeile>` | hoch / mittel / niedrig | offen |

**Ohne Befund:** <geprüfte Punkte>
```
