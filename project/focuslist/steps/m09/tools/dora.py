"""Berechnet die fünf DORA-Metriken aus einer Deployment-Liste.

Aufruf: python tools/dora.py [deployments.csv]
Hat die Datei eine Spalte "phase", entsteht eine Spalte pro Phase.
"""
import csv
import sys
from datetime import datetime
from pathlib import Path
from statistics import median


def hours(start, end):
    return (datetime.fromisoformat(end) - datetime.fromisoformat(start)).total_seconds() / 3600


def duration(values):
    if not values:
        return "–"
    value = median(values)
    return f"{value:.1f} h" if value >= 1 else f"{value * 60:.0f} min"


def metrics(rows):
    failed = [r for r in rows if r["result"] == "failed"]
    days = max(hours(rows[0]["deployed_at"], rows[-1]["deployed_at"]) / 24, 1)
    return {
        "Deployments": str(len(rows)),
        "Change Lead Time": duration([hours(r["changed_at"], r["deployed_at"]) for r in rows]),
        "Deployment Frequency": f"{len(rows) / days:.1f} pro Tag",
        "Failed Deployment Recovery Time": duration(
            [hours(r["deployed_at"], r["recovered_at"]) for r in failed if r["recovered_at"]]),
        "Change Fail Rate": f"{len(failed) / len(rows):.0%}",
        "Deployment Rework Rate": f"{sum(r['kind'] == 'fix' for r in rows) / len(rows):.0%}",
    }


def main():
    path = Path(sys.argv[1] if len(sys.argv) > 1 else "deployments.csv")
    if not path.exists():
        sys.exit(f"Datei nicht gefunden: {path}")
    with path.open(encoding="utf-8") as file:
        rows = list(csv.DictReader(file))
    if not rows:
        sys.exit(f"Keine Deployments in {path}")

    phases = {}
    for row in rows:
        phases.setdefault(row.get("phase") or "gesamt", []).append(row)
    results = {name: metrics(group) for name, group in phases.items()}

    print(f"{'Metrik':<34}" + "".join(f"{name:>14}" for name in results))
    for key in next(iter(results.values())):
        print(f"{key:<34}" + "".join(f"{values[key]:>14}" for values in results.values()))


if __name__ == "__main__":
    main()
