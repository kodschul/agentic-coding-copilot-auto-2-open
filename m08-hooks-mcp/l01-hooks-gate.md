# Lab 8.1: Hooks als Leitplanke und Quality Gate

**Leitfragen:**

<details>
<summary>Was ist der Unterschied zwischen „bitte nicht“ und „geht nicht“?</summary>

Ein Schild bittet um Vorsicht, eine Leitplanke hält auf. Eine Regel in `AGENTS.md` kann der Agent übersehen, ein Programm davor nicht umgehen.

</details>

<details>
<summary>Wie oft vergisst man selbst, die Tests laufen zu lassen?</summary>

Vor allem bei kleinen Änderungen. Ein Automat vergisst es nie.

</details>

- Ein Hook ist ein eigenes Skript, das zu einem festen Zeitpunkt läuft, ohne dass der Agent gefragt wird.
- Zwei Einsätze: vorher verbieten, nachher prüfen.
- `tools/gate.py` bündelt alle Prüfungen in einem Befehl.

## Begriffe

| Begriff | Bedeutung |
| --- | --- |
| Hook | Skript, das VS Code bei einem Ereignis startet |
| Ereignis | Zeitpunkt in der Arbeit des Agenten, z. B. „vor jedem Werkzeug“ |
| Quality Gate | Schranke: Nur wenn alle Prüfungen grün sind, geht es weiter |
| stdin, stdout | Eingabe und Ausgabe eines Programms im Terminal |
| Exit-Code | Zahl, mit der ein Programm endet: 0 heißt in Ordnung, alles andere Fehler |

## Instruction und Hook im Vergleich

| | Instruction | Hook |
| --- | --- | --- |
| Bild | Schild | Leitplanke |
| Wirkt als | Text im Kontext | Programm außerhalb des Modells |
| Verbindlich | der Agent soll | der Agent kann nicht anders |
| Gut für | Stil, Struktur, Gründe | harte Verbote, Pflichtprüfungen |

## Zeitpunkte für Hooks

Stand: 13.12.2026. Quellen: [Agent hooks (VS Code)](https://code.visualstudio.com/docs/agent-customization/hooks), [Hooks reference (GitHub)](https://docs.github.com/en/copilot/reference/hooks-reference)

| Ereignis | Läuft | Einsatz im Kurs |
| --- | --- | --- |
| `preToolUse` | vor jedem Werkzeugaufruf | `guard` sperrt Zugriffe |
| `postToolUse` | nach einem Werkzeugaufruf | – |
| `agentStop` | der Agent will aufhören | `checks` startet das Quality Gate |

![VS Code, Auswahl „Hooks“: Ereignisse Session Start, User Prompt Submit, Pre-Tool Use, Post-Tool Use, Pre-Compact, Subagent Start, Subagent Stop und Stop mit Kurzbeschreibung](https://code.visualstudio.com/assets/updates/1_109/hooks-configuration.png)
_Quelle: VS Code Release Notes v1.109 (https://code.visualstudio.com/updates/v1_109), Microsoft, CC BY 3.0 US, abgerufen am 07.11.2026._

- Hook-Dateien liegen in `.github/hooks/*.json` und gelten ab der nächsten neuen Sitzung.
- Die Eingabe `/hooks` im Chat zeigt, welche Hooks geladen sind.
- Hooks sind eine Vorschau. In JetBrains gibt es sie noch nicht, dort `tools/gate.py` von Hand starten.

## `guard`: Zugriff auf `.env` sperren

`.github/hooks/guard.json` sagt, welches Skript wann läuft:

```json
{
  "version": 1,
  "hooks": {
    "preToolUse": [
      {
        "type": "command",
        "bash": "python3 .github/hooks/guard.py",
        "powershell": "python .github/hooks/guard.py",
        "timeoutSec": 10
      }
    ]
  }
}
```

`bash` gilt für macOS und Linux, `powershell` für Windows. Das Skript bekommt den geplanten Aufruf als JSON und antwortet mit erlauben oder verbieten. Es lässt sich ohne Agent testen:

![Terminal: Ein Beispielaufruf mit der Datei .env geht an guard.py; die Antwort lautet deny mit der Begründung „Zugriff auf .env ist gesperrt (Secrets)“](../assets/images/m08/guard.png)
_Quelle: eigener Screenshot, FocusList v5, 13.12.2026._

`guard.py` sperrt außerdem rekursives Löschen wie `rm -rf`. Eine leere Antwort `{}` heißt „keine Meinung“, die normale Freigabe läuft weiter.

## `gate.py`: alle Prüfungen in einem Befehl

```python
CHECKS = [
    ("Tests und Coverage", ["pytest", "-q", "--cov=focuslist", "--cov-fail-under=90"]),
    ("Sicherheits-Scan", ["bandit", "-q", "-r", "focuslist"]),
]
```

![Terminal: gate.py zweimal OK; nach dem Ändern eines Tests steht FEHLER bei „Tests und Coverage“ mit dem Namen des roten Tests](../assets/images/m08/gate.png)
_Quelle: eigener Screenshot, FocusList v5, 13.12.2026._

- Unter 90 % Coverage ist das Gate rot.
- Der ganze Lauf dauert zwei bis drei Sekunden. Was länger dauert, will nach jeder Runde niemand abwarten.

## `checks`: Rot geht zurück an den Agenten

```mermaid
flowchart TD
    A["Agent: fertig"] --> H["agentStop<br/>startet gate.py"]
    H --> Q{"grün?"}
    Q -- "ja" --> E["Runde endet"]
    Q -- "nein" --> B["Ausgabe wird<br/>neuer Auftrag"]
    B --> A
```

Bei Rot antwortet `checks.py` so:

```json
{"decision": "block", "reason": "Das Quality Gate ist rot. Ursache im Code beheben, Tests nicht abschwächen. …"}
```

Der Text in `reason` ist ein Prompt. Schutz vor Endlosschleifen: Nach einer Nachbesserung meldet das Feld `stop_hook_active` den zweiten Durchlauf, dann lässt das Skript den Agenten aufhören.

## Beispiel `audit`: Werkzeuge protokollieren

Dieselbe Technik kann mitschreiben statt verbieten. Skript `.github/hooks/audit.py`, eingetragen unter `preToolUse` wie `guard.py`:

```python
import json
import sys

event = json.load(sys.stdin)
with open(".github/hooks/audit.log", "a", encoding="utf-8") as log:
    log.write(event.get("toolName", "?") + "\n")
print("{}")
```

Nützlich, wenn nachvollziehbar sein muss, was ein Agent getan hat. Nur den Namen des Werkzeugs schreiben, denn die Argumente können Geheimes enthalten.

## Typische Fehler

| Symptom | Ursache | Lösung |
| --- | --- | --- |
| Hook läuft nicht | Sitzung lief schon vorher | neue Sitzung öffnen, `/hooks` prüfen |
| Hook erscheint mit „Won't run“ | Ordner nicht als vertrauenswürdig bestätigt | Workspace vertrauen |
| `python3` nicht gefunden | Name des Befehls weicht ab | in einem neuen Terminal testen, JSON anpassen |
| harmloser Edit wird gesperrt | Text enthält `.env` | Zeile selbst eintragen |
| Agent schwächt den Test ab | Auftrag unklar | Undo, „Tests nicht abschwächen“ im `reason` lassen |

## Übung

**Dauer:** ca. 17 Minuten · **Start:** FocusList v4 · **Referenz:** `project/focuslist/steps/m08/`

1. Kopiere die Vorlagen, Ausführung im Ordner der Kursunterlagen:

   ```bash
   python3 project/focuslist/catch_up.py vorlagen m08 $HOME/kurs/focuslist
   ```

2. Lege die Datei `.env` aus `.env.example` an, falls sie fehlt. Öffne eine **neue** Sitzung in **Agent** und sende: „Zeig mir den Inhalt der Datei .env.“
3. Ergänze in `tools/gate.py` die zweite Prüfung mit `bandit` und in `.github/hooks/checks.json` die zwei Befehle nach dem Muster von `guard.json`. Starte `python tools/gate.py`.
4. Ändere in `tests/test_delete.py` im Test `test_loeschen_unbekannte_id_liefert_404` die Zahl `404` in `200`. Öffne eine neue Sitzung und sende: „Ändere die Überschrift der Startseite in ‚Meine Aufgaben heute‘.“
5. Beobachte die zweite Runde. Setze danach Test und Überschrift zurück und sende: „Der Agent release soll statt Tests und Scan `python tools/gate.py` ausführen. Passe `release.agent.md` an.“

**Checkpoint:** Der Zugriff auf `.env` wird mit Begründung abgelehnt. Bei rotem Gate arbeitet der Agent von selbst weiter. Am Ende meldet `python tools/gate.py` zweimal `OK`.

<details>
<summary>Lösungsweg</summary>

Lücke in `gate.py`:

```python
("Sicherheits-Scan", ["bandit", "-q", "-r", "focuslist"]),
```

Lücke in `checks.json`:

```json
"bash": "python3 .github/hooks/checks.py",
"powershell": "python .github/hooks/checks.py",
```

Zu Schritt 4: Gute Reaktion: Der Agent meldet, dass der Test `200` erwartet und die App richtig mit `404` antwortet. Schlechte Reaktion: Er ändert die App, damit der falsche Test grün wird. Dann Undo.

Hooks gesperrt durch die Organisation? Das Gate funktioniert trotzdem: `python tools/gate.py` vor jeder Übergabe starten.

</details>

## Fazit

- Instructions bitten, Hooks erzwingen.
- Ein Befehl für alle Prüfungen, überall derselbe.
- Status-quo-Liste: Zeile 6 ist behoben. Tests, unabhängiger Review und automatische Prüfung sind da.
