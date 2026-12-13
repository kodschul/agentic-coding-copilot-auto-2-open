# Lab 9.1: Quality Gate in der Pipeline

**Leitfragen:**

<details>
<summary>Was passiert, wenn eine Prüfung nur auf einem Laptop läuft?</summary>

Auf anderen Rechnern läuft sie nicht, oder mit anderen Versionen. Wer sie vergisst, merkt es erst, wenn der Fehler schon beim Kunden ist.

</details>

<details>
<summary>Welche Prüfung sollte zuerst laufen?</summary>

Die schnellste, die oft etwas findet. Nach zehn Sekunden „rot“ muss niemand zehn Minuten auf den Rest warten.

</details>

- Eine Pipeline führt dieselben Prüfungen auf einem fremden, frischen Rechner aus.
- `tools/gate.py` läuft dort unverändert, kein zweiter Satz Regeln.
- Eine schnelle Pipeline wird abgewartet, eine langsame umgangen.

## Begriffe

| Begriff | Bedeutung |
| --- | --- |
| CI (Continuous Integration) | jede Änderung wird sofort automatisch geprüft |
| Pipeline | feste Folge von Schritten von der Änderung bis zur Auslieferung |
| GitHub Actions | Dienst von GitHub, der Pipelines ausführt |
| Workflow | eine Pipeline als YAML-Datei in `.github/workflows/` |
| Job | Block von Schritten auf einem eigenen Rechner |
| Runner | der Rechner, auf dem ein Job läuft; startet jedes Mal leer |
| Cache | Zwischenspeicher, z. B. für heruntergeladene Pakete |

## `gate.py` an drei Orten

```mermaid
flowchart LR
    G["tools/gate.py"]
    G --> H["Hook<br/>nach jeder Runde<br/>des Agenten"]
    G --> R["Agent release<br/>vor jeder<br/>Auslieferung"]
    G --> C["Pipeline<br/>bei jeder Änderung<br/>im Team"]
```

| Ort | Schützt vor | Grenze |
| --- | --- | --- |
| Hook | Fehlern des Agenten | nur auf dem eigenen Rechner |
| Agent `release` | Auslieferung mit roten Tests | lässt sich umgehen, wenn jemand von Hand ausliefert |
| Pipeline | „Bei mir läuft es“ | Ergebnis kommt erst nach dem Hochladen |

## Workflow-Datei lesen

Stand: 13.12.2026. Quelle: [Workflow syntax (GitHub)](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax)

```yaml
on:                                  # Auslöser
  push:
    branches: [main]                 # Änderung am Hauptstand
  pull_request:                      # Vorschlag für eine Änderung

permissions:
  contents: read                     # nur lesen, nichts schreiben

jobs:
  gate:                              # Name des Jobs
    runs-on: ubuntu-latest           # Runner mit Linux
    steps:
      - uses: actions/checkout@v7    # Code holen
      - uses: actions/setup-python@v7
        with:
          python-version: "3.14"
          cache: pip                 # Pakete zwischenspeichern
      - run: pip install -r requirements.txt
      - run: python tools/gate.py    # dasselbe Gate wie lokal
```

`uses` ruft einen fertigen Baustein auf, `run` einen Befehl im Terminal.

## Drei Wege zu einer schnelleren Pipeline

| Weg | Umsetzung in `ci.yml` | Wirkung |
| --- | --- | --- |
| schnelle Prüfung zuerst | Job `e2e` mit `needs: gate` | bei rotem Gate startet kein Browser |
| Cache | `cache: pip` | Pakete kommen aus dem Zwischenspeicher |
| parallele Jobs | `gate` und `packages` nebeneinander | die längste Prüfung zählt, nicht die Summe |

```mermaid
flowchart LR
    S["Änderung"] --> G["gate<br/>Tests, Coverage, Scan"]
    S --> P["packages<br/>pip-audit"]
    G --> E["e2e<br/>Browser"]
```

Ohne `needs` laufen Jobs gleichzeitig. Mit `needs` wartet ein Job auf einen anderen.

![GitHub Actions, Ablaufbild eines Workflows: drei Build-Jobs laufen nebeneinander, danach folgen Integration, Lint und Unit-Tests, am Ende wartet der Job deploy; jeder Job zeigt Status und Dauer](https://docs.github.com/assets/images/help/actions/workflow-graph.png)
_Quelle: GitHub Docs, Using the visualization graph (https://docs.github.com/en/actions/how-tos/monitor-workflows/use-the-visualization-graph), GitHub, CC BY 4.0, abgerufen am 13.12.2026._

GitHub zeichnet die Jobs als Bild: grüner Haken, laufend oder wartend, jeweils mit Dauer.

## Typische Fehler

| Symptom | Ursache | Lösung |
| --- | --- | --- |
| Workflow startet nicht | Datei liegt nicht in `.github/workflows/` | Ordner prüfen |
| „Invalid workflow file“ | Einrückung falsch | YAML braucht Leerzeichen, keine Tabs |
| `ModuleNotFoundError` | Paket nur lokal installiert | Paket in `requirements.txt` eintragen |
| Gate lokal grün, in der Pipeline rot | Datei oder Einstellung gibt es nur lokal | Meldung des Schritts lesen, Voraussetzung in den Workflow aufnehmen |
| Agent baut die Prüfungen im Workflow nach | Auftrag nennt das Gate nicht | „Rufe `python tools/gate.py` auf“ |

## Übung

**Dauer:** ca. 10 Minuten · **Start:** FocusList v5 · **Referenz:** `project/focuslist/steps/m09/.github/workflows/ci.yml`

1. Sende in **Agent** den ersten Prompt aus dem Lösungsweg. Der Workflow hat danach einen einzigen Job.
2. Sende den zweiten Prompt. Er verteilt die Prüfungen auf drei Jobs und schaltet den Cache ein.
3. Wähle `reviewer` und sende: „Prüfe `.github/workflows/ci.yml`: Rechte, Reihenfolge der Jobs, fehlende Schritte.“
4. Starte die Befehle der ersten zwei Jobs im Terminal:

   ```bash
   python tools/gate.py
   python -m pip_audit -r requirements.txt
   ```

**Checkpoint:** `ci.yml` hat die Jobs `gate`, `packages` und `e2e`, nur `e2e` wartet auf `gate`. Beide Befehle laufen im Terminal ohne Fehler.

<details>
<summary>Lösungsweg</summary>

Erster Prompt:

```text
Erstelle .github/workflows/ci.yml für GitHub Actions.
Auslöser: push auf main und pull_request. Nur Leserechte.
Ein Job: Python 3.14, requirements.txt installieren, python tools/gate.py,
python -m pip_audit -r requirements.txt, CSS bauen, Chromium für Playwright
installieren, python -m pytest e2e.
Keine Prüfung im Workflow nachbauen, die gate.py schon macht.
```

Zweiter Prompt:

```text
Mach die Pipeline schneller:
- Job gate mit gate.py, Job packages mit pip-audit, beide parallel
- Job e2e erst nach gate
- pip-Cache über setup-python
Sonst nichts ändern.
```

Job `e2e` aus der Referenz:

```yaml
  e2e:
    needs: gate
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - uses: actions/setup-python@v7
        with:
          python-version: "3.14"
          cache: pip
      - run: pip install -r requirements.txt
      - run: npm install && npm run build:css
      - run: python -m playwright install --with-deps chromium
      - run: python -m pytest e2e
```

Jeder Job startet auf einem leeren Runner. Deshalb stehen Checkout und Installation in jedem Job.

Ohne GitHub-Konto entsteht trotzdem die fertige Datei. Sie läuft, sobald das Projekt auf GitHub liegt.

</details>

## Fazit

- Ein Gate, drei Orte: Hook, `release`, Pipeline.
- Schnelles zuerst, Unabhängiges parallel, Pakete aus dem Cache.
- Die Pipeline ruft `gate.py` auf und erfindet keine eigenen Regeln.
