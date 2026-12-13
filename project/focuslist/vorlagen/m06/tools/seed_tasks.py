"""Erzeugt viele Beispielaufgaben in data/viele.json (Original bleibt unverändert).

Aufruf: python tools/seed_tasks.py [Anzahl]
"""
import json
import sys
from pathlib import Path

TARGET = Path("data/viele.json")
PRIORITIES = ("low", "medium", "high")


def main():
    count = int(sys.argv[1]) if len(sys.argv) > 1 else 20000
    tasks = [
        {"id": i, "title": f"Beispielaufgabe {i}", "priority": PRIORITIES[i % 3], "done": i % 4 == 0}
        for i in range(1, count + 1)
    ]
    TARGET.write_text(json.dumps(tasks, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"{count} Aufgaben in {TARGET}")


if __name__ == "__main__":
    main()
