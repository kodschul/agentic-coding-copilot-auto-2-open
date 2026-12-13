"""Zeigt die offenen Aufgaben der laufenden FocusList im Terminal.

Aufruf: python tools/client.py [Adresse]
"""
import json
import sys
from urllib.request import urlopen

LABELS = {"high": "hoch", "medium": "mittel", "low": "niedrig"}


def fetch_open_tasks(base_url):
    with urlopen(f"{base_url}/api/tasks?status=open", timeout=5) as response:
        return json.load(response)


def main():
    base_url = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:5000"
    try:
        tasks = fetch_open_tasks(base_url)
    except OSError as error:
        sys.exit(f"FocusList nicht erreichbar unter {base_url}: {error}")
    print(f"{len(tasks)} offene Aufgaben")
    for task in tasks:
        print(f"  {task['id']:>3}  {LABELS.get(task['priority'], task['priority']):<8} {task['title']}")


if __name__ == "__main__":
    main()
