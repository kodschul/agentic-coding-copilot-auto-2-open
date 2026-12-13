# Cheatsheet Modul 9: Pipeline und DORA-Metriken

Stand: 12/2026

## GitHub-Actions-Workflow

| Schlüssel | Bedeutung |
| --- | --- |
| `.github/workflows/ci.yml` | Ort der Datei |
| `on` | Auslöser, z. B. `push`, `pull_request` |
| `permissions: contents: read` | nur Leserechte |
| `jobs.<name>.runs-on` | Runner, z. B. `ubuntu-latest` |
| `needs: gate` | erst nach dem Job `gate` starten |
| `uses` | fertiger Baustein, z. B. `actions/checkout@v7` |
| `run` | Befehl im Terminal |
| `cache: pip` | Pakete zwischenspeichern (in `setup-python`) |

## Pipeline beschleunigen

1. Schnelle Prüfungen zuerst.
2. Unabhängige Jobs parallel.
3. Pakete aus dem Cache.
4. Langsame Prüfungen mit `needs` nach hinten.

## DORA-Metriken

| Metrik | Berechnung in `dora.py` |
| --- | --- |
| Change Lead Time | Median `changed_at` → `deployed_at` |
| Deployment Frequency | Anzahl pro Tag |
| Failed Deployment Recovery Time | Median `deployed_at` → `recovered_at` |
| Change Fail Rate | `failed` / alle |
| Deployment Rework Rate | `fix` / alle |

## Befehle

| Befehl | Wirkung |
| --- | --- |
| `python tools/gate.py` | Quality Gate, lokal und in der Pipeline |
| `python -m pip_audit -r requirements.txt` | Pakete auf bekannte Lücken prüfen |
| `python tools/dora.py` | Metriken der eigenen Auslieferungen |
| `python tools/dora.py deployments-sample.csv` | Vergleich ohne und mit Gate |
