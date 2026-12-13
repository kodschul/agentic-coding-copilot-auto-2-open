# Cheatsheet Modul 4: Instructions und Architektur-Prompts

Stand: 12/2026

## Regeldateien

| Datei | Gilt für | Frontmatter |
| --- | --- | --- |
| `AGENTS.md` | jede Anfrage | nein |
| `.github/copilot-instructions.md` | jede Anfrage; nötig in JetBrains | nein |
| `.github/instructions/<name>.instructions.md` | Dateien, die `applyTo` trifft | ja |

## Abschnitte für `AGENTS.md`

| Abschnitt | Inhalt |
| --- | --- |
| Stack | Sprache, Framework, Versionen |
| Schichten | Datei und Aufgabe, je eine Zeile |
| Befehle | Start, Tests, Build |
| Konventionen | was der Code nicht zeigt |
| Verbote | klare Grenzen |

Höchstens 40 Zeilen. Prüffrage: Ist die Regel mit Ja oder Nein entscheidbar?

## Muster für `applyTo`

| Muster | Trifft |
| --- | --- |
| `"tests/**"` | alles unter `tests/` |
| `"focuslist/templates/**"` | alle Templates |
| `"**/*.java"` | alle Java-Dateien |
| `"src/**/*.cs,tests/**/*.cs"` | mehrere Muster, durch Komma getrennt |

## Architektur-Prompt

```text
Ziel: Der Code folgt dieser Struktur: <Dateien mit Aufgabe>.
Vorgaben: Verhalten bleibt gleich. Ausnahmen: <…>. Keine neuen Pakete.
Fertig, wenn: alle Tests grün, Oberfläche unverändert.
Nenne zuerst die betroffenen Dateien und die Reihenfolge.
```

## Schichten

| Schicht | FocusList | Java, C# |
| --- | --- | --- |
| Controller | `routes.py` | `TaskController` |
| Service | `tasks.py` | `TaskService` |
| Repository | `store.py` | `TaskRepository` |
