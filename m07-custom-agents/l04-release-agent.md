# Lab 7.4: Agent `release` und Deploy auf Staging

**Leitfragen:**

<details>
<summary>Was prüft man im eigenen Team, bevor etwas live geht?</summary>

Meist: Tests grün, Sicherheitsprüfung, Sicherung der Daten, jemand hat zugestimmt. Oft fehlt der letzte Blick, ob die neue Version wirklich antwortet.

</details>

<details>
<summary>Welchen Schritt würde man nie automatisch freigeben?</summary>

Den, der andere Menschen betrifft oder sich schwer rückgängig machen lässt: ausliefern, Daten löschen, Geld bewegen.

</details>

- Ein Deploy folgt immer derselben Reihenfolge.
- Der Agent startet ein geprüftes Skript und denkt sich keine eigenen Befehle aus.
- Die Freigabe gibt ein Mensch. Ergebnis ist FocusList v4 auf Staging.

## Begriffe

| Begriff | Bedeutung |
| --- | --- |
| Staging | Probebühne: läuft wie die echte Umgebung, aber ohne echte Nutzer |
| Produktion | Umgebung, in der echte Nutzer arbeiten |
| Backup | Sicherheitskopie der Daten |
| Deployment | eine einzelne Auslieferung |

## Reihenfolge beim Deploy

```mermaid
flowchart LR
    T["Tests"] --> S["Scan"] --> F{"Freigabe<br/>Mensch"}
    F -- "ja" --> B["Backup"] --> D["Deploy"] --> K["Kontrolle"]
    F -- "nein" --> X["Ende"]
```

| Schritt | Befehl | Bei Fehler |
| --- | --- | --- |
| Tests | `python -m pytest` | abbrechen |
| Scan | `python -m bandit -q -r focuslist` | abbrechen |
| Freigabe | Frage im Chat | abbrechen ohne klares Ja |
| Backup, Deploy, Kontrolle | `python tools/deploy.py staging` | melden, nichts reparieren |

## Auslieferung mit `tools/deploy.py`

`tools/deploy.py` fasst die riskanten Schritte zusammen:

- stoppt die alte App
- sichert die Daten mit `scripts/backup-tasks.ps1` aus Lab 5.3; ohne PowerShell kopiert das Skript die Datei selbst
- kopiert die neue Version nach `$HOME/kurs/staging` und startet sie auf Port 5050
- ruft die Startseite auf und prüft, ob sie antwortet
- schreibt eine Zeile in `deployments.csv`

![Terminal: deploy.py staging durchläuft vier Schritte und endet mit „Deploy ok“; darunter deployments.csv mit zwei Zeilen](../assets/images/m07/deploy.png)
_Quelle: eigener Screenshot, FocusList v4, 13.12.2026._

| Spalte | Bedeutung |
| --- | --- |
| `changed_at` | letzte Änderung am Code |
| `deployed_at` | Zeitpunkt der Auslieferung |
| `result` | `ok` oder `failed` |
| `recovered_at` | wann ein Fehlschlag behoben war |
| `kind` | `feature` oder `fix` (Reparatur nach einem Fehlschlag) |

Ein Skript tut jedes Mal dasselbe und lässt sich lesen und prüfen. Ein Agent, der frei kopiert und löscht, geht jedes Mal einen anderen Weg.

In Firmen liefert meist eine zentrale Pipeline aus. Reihenfolge und Freigabe bleiben gleich.

## Agent-Datei `release.agent.md`

```markdown
---
name: release
description: Liefert die FocusList auf die Staging-Umgebung aus. … Ändert keinen Code.
tools: ['read', 'search', 'execute']
---

3. **Freigabe:** Ergebnis von Tests und Scan zeigen und fragen: „Auf Staging ausliefern?“
   Ohne klares Ja abbrechen.

## Grenzen
- Nur diese drei Befehle ausführen, keine eigenen Kopier- oder Löschbefehle.
- Bei einem Fehler nichts reparieren, sondern berichten.
```

Kein `edit`: Wer ausliefert, ändert nichts mehr. Sonst geht ungeprüfter Code live.

## Typische Fehler

| Symptom | Ursache | Lösung |
| --- | --- | --- |
| „Port 5050 ist von einem anderen Programm belegt“ | fremdes Programm auf dem Port | Programm beenden, erneut starten |
| „Deploy fehlgeschlagen“ | App startet nicht | `$HOME/kurs/staging/app.log` lesen |
| `No module named flask` | venv im Terminal des Agenten nicht aktiv | „Nutze das Python aus `.venv`“ |
| Agent liefert ohne Frage aus | Freigabe fehlt im Ablauf | Schritt 3 ergänzen |

## Übung

**Dauer:** ca. 14 Minuten · **Start:** FocusList mit „Aufgabe bearbeiten“ · **Referenz:** `project/focuslist/steps/m07/.github/agents/release.agent.md`

1. Fülle in `.github/agents/release.agent.md` die zwei Lücken: Freigabe und Verhalten bei einem Fehler.
2. Öffne eine neue Sitzung, wähle `release` und sende: „Liefere den aktuellen Stand auf Staging aus.“
3. Prüfe die Ergebnisse von Tests und Scan und antworte mit „Ja, ausliefern“.
4. Öffne <http://127.0.0.1:5050> und lege eine Aufgabe an.
5. Liefere ein zweites Mal aus und prüfe, ob die Aufgabe noch da ist.

**Checkpoint:** Staging läuft auf Port 5050, die Aufgabe hat das zweite Deployment überstanden, `deployments.csv` hat zwei Zeilen. Das ist FocusList v4.

<details>
<summary>Lösungsweg</summary>

Beide Lücken stehen oben unter „Agent-Datei“. Erwarteter Bericht:

```markdown
| Schritt | Ergebnis |
| --- | --- |
| Tests | 62 passed |
| Scan | kein Fund |
| Freigabe | erteilt |
| Deploy | http://127.0.0.1:5050/, ok |
```

Das Skript überschreibt vorhandene Daten auf Staging nie. Ab dem zweiten Lauf liegt zusätzlich eine Sicherung in `$HOME/kurs/staging/backups`.

Ohne Agent geht es auch von Hand: die drei Befehle aus der Tabelle nacheinander ausführen.

</details>

## Fazit

- Riskante Schritte gehören in ein geprüftes Skript.
- Der Agent führt aus, der Mensch gibt frei.
- Jede Auslieferung hinterlässt eine Zeile im Protokoll.
