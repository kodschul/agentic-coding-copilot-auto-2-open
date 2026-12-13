# Lab 9.2: DORA-Metriken und Change Failure Rate

**Leitfragen:**

<details>
<summary>Woran erkennt man, ob ein Team gut ausliefert?</summary>

Änderungen kommen schnell an, und sie gehen selten schief. Beides zusammen zählt. Schnell und kaputt ist so wenig gut wie sicher und einmal im Jahr.

</details>

<details>
<summary>Was nützt doppelt so viel Code, wenn jede dritte Auslieferung Ärger macht?</summary>

Wenig. Die gewonnene Zeit geht in Reparaturen, und Nutzer verlieren Vertrauen.

</details>

- DORA misst Softwareauslieferung mit fünf Zahlen.
- Mehr Code ist kein Ziel, gelungene Auslieferungen sind es.
- Die Zahlen für FocusList stehen schon in `deployments.csv`.

## Begriffe

| Begriff | Bedeutung |
| --- | --- |
| DORA | Forschungsprogramm von Google Cloud zur Softwareauslieferung („DevOps Research and Assessment“) |
| Deployment | eine Auslieferung, z. B. auf Staging |
| Change Failure Rate | Anteil der Auslieferungen, die sofort repariert werden müssen |
| Hotfix | eilige Reparatur nach einer fehlgeschlagenen Auslieferung |
| Median | mittlerer Wert einer sortierten Liste; ein einzelner Ausreißer verzerrt ihn kaum |

## Fünf Metriken in einfachen Worten

Stand: 13.12.2026. Quelle: [DORA’s software delivery performance metrics](https://dora.dev/guides/dora-metrics/)

| Metrik | Frage | Besser |
| --- | --- | --- |
| Change Lead Time | Wie lange braucht eine fertige Änderung bis zum Nutzer? | kürzer |
| Deployment Frequency | Wie oft wird ausgeliefert? | öfter |
| Failed Deployment Recovery Time | Wie schnell ist ein Fehlschlag behoben? | schneller |
| Change Fail Rate | Welcher Anteil der Auslieferungen schlägt fehl? | kleiner |
| Deployment Rework Rate | Welcher Anteil sind ungeplante Reparaturen? | kleiner |

- Die ersten drei messen Durchsatz, die letzten zwei Instabilität.
- „Change Failure Rate“ und „Change Fail Rate“ meinen dasselbe.
- Bis 2023 waren es vier Metriken („Four Keys“), seit 2024 sind es fünf ([Geschichte der Metriken](https://dora.dev/insights/dora-metrics-history/)).

## Mehr Code, gleiche Auslieferung

Laut DORA-Report 2025 wirkt KI wie ein Verstärker: Sie vergrößert vorhandene Stärken und vorhandene Schwächen ([State of AI-assisted Software Development 2025](https://dora.dev/research/2025/dora-report/), abgerufen am 13.12.2026).

```mermaid
flowchart LR
    K["Agent schreibt<br/>mehr Code"] --> Q{"Prüfung<br/>automatisch?"}
    Q -- "nein" --> S["Stau beim Review,<br/>mehr Fehlschläge"]
    Q -- "ja" --> G["mehr gelungene<br/>Auslieferungen"]
```

## Change Failure Rate senken

| Maßnahme | Wirkung | In FocusList |
| --- | --- | --- |
| kleine Änderungen | weniger kann schiefgehen, Ursache schnell gefunden | ein Feature pro Auftrag |
| Tests | Fehler fallen vor der Auslieferung auf | `test-writer`, `tester` |
| unabhängiger Review | zweiter Blick ohne Betriebsblindheit | `reviewer` |
| Quality Gate | Rot hält die Auslieferung an | `gate.py` |
| geprüftes Deploy-Skript | jedes Mal derselbe Weg | `deploy.py`, Agent `release` |

## Vergleich vor und nach dem Gate

`deployments-sample.csv` ist ein erfundener Verlauf: 15 Auslieferungen ohne Gate, 15 mit Gate.

![Terminal: python tools/dora.py deployments-sample.csv zeigt zwei Spalten; ohne Gate Lead Time 28,0 Stunden, Fail Rate 33 Prozent, Recovery Time 6,0 Stunden; mit Gate 6,0 Stunden, 13 Prozent und 38 Minuten](../assets/images/m09/dora.png)
_Quelle: eigener Screenshot, FocusList v6, 13.12.2026._

Ohne Gate scheitern 5 von 15 Auslieferungen, mit Gate 2 von 15. Das sind 33 % gegen 13 %.

Grenzen beim Lesen:

- Zwei oder drei Deployments sagen noch nichts, ein Verlauf über Wochen schon.
- Nur dieselbe Anwendung mit sich selbst vergleichen, nicht Teams untereinander.
- Wird eine Zahl zum Ziel, wird sie geschönt. Dann zählt etwa ein Fehlschlag plötzlich nicht mehr als Fehlschlag.

## Typische Fehler

| Symptom | Ursache | Lösung |
| --- | --- | --- |
| Recovery Time leer oder `–` | kein Fehlschlag in der Liste | richtig so |
| `ZeroDivisionError` | nur ein Deployment, Zeitraum ist 0 | mindestens einen Tag ansetzen |
| Lead Time viel höher als in der Referenz | Mittelwert statt Median | im Prompt „Median“ verlangen |
| `Datei nicht gefunden: deployments.csv` | Terminal steht im falschen Ordner | in den Projektordner wechseln |

## Übung

**Dauer:** ca. 10 Minuten · **Start:** FocusList v5 mit `ci.yml` · **Referenz:** `project/focuslist/steps/m09/tools/dora.py`

1. Kopiere die Beispieldaten, Ausführung im Ordner der Kursunterlagen:

   ```bash
   python3 project/focuslist/catch_up.py vorlagen m09 $HOME/kurs/focuslist
   ```

2. Lass `tools/dora.py` schreiben, Prompt im Lösungsweg.
3. Starte das Skript mit den eigenen Auslieferungen:

   ```bash
   python tools/dora.py
   ```

4. Starte es mit dem Beispielverlauf und vergleiche mit dem Bild oben:

   ```bash
   python tools/dora.py deployments-sample.csv
   ```

**Checkpoint:** Die Change Fail Rate im Beispiel beträgt 33 % ohne Gate und 13 % mit Gate. Das ist FocusList v6.

<details>
<summary>Lösungsweg</summary>

Prompt für Schritt 2:

```text
Schreibe tools/dora.py, nur mit der Standardbibliothek.
Aufruf: python tools/dora.py [datei.csv], ohne Angabe deployments.csv.
Spalten: id, changed_at, deployed_at, result (ok/failed), recovered_at,
kind (feature/fix), optional phase.
Gib eine Tabelle aus, bei vorhandener Spalte phase eine Wertespalte je Phase:
- Deployments: Anzahl
- Change Lead Time: Median von changed_at bis deployed_at
- Deployment Frequency: Anzahl pro Tag, Zeitraum mindestens 1 Tag
- Failed Deployment Recovery Time: Median von deployed_at bis recovered_at, nur failed
- Change Fail Rate: Anteil failed
- Deployment Rework Rate: Anteil kind = fix
Unter 1 Stunde in Minuten ausgeben, ohne Werte ein „–“.
```

Ausgabe für zwei eigene Auslieferungen (Werte je nach Verlauf verschieden):

```text
Metrik                                    gesamt
Deployments                                    2
Change Lead Time                           1 min
Deployment Frequency                 2.0 pro Tag
Failed Deployment Recovery Time                –
Change Fail Rate                              0%
Deployment Rework Rate                        0%
```

Der Kern der Berechnung:

```python
failed = [r for r in rows if r["result"] == "failed"]
"Change Fail Rate": f"{len(failed) / len(rows):.0%}",
```

Weichen die Zahlen ab, dem Agenten die erwarteten Werte aus dem Bild geben und die Ursache suchen lassen.

</details>

## Fazit

- Fünf Zahlen: drei für Durchsatz, zwei für Instabilität.
- Tests, Review und Gate senken die Change Failure Rate.
- Verlauf beobachten, einzelne Werte nicht überbewerten.
