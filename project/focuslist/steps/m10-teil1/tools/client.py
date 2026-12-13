"""Zeigt die offenen Aufgaben der laufenden FocusList im Terminal.

Aufruf: python tools/client.py [Adresse]
Anmeldung über die Umgebungsvariablen FOCUSLIST_USER und FOCUSLIST_PASSWORD.
"""
import base64
import json
import os
import sys
from urllib.error import HTTPError
from urllib.request import Request, urlopen

LABELS = {"high": "hoch", "medium": "mittel", "low": "niedrig"}


def fetch_open_tasks(base_url):
    login = f"{os.environ.get('FOCUSLIST_USER', '')}:{os.environ.get('FOCUSLIST_PASSWORD', '')}"
    headers = {"Authorization": "Basic " + base64.b64encode(login.encode()).decode()}
    with urlopen(Request(f"{base_url}/api/tasks?status=open", headers=headers), timeout=5) as response:
        return json.load(response)


def main():
    base_url = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:5000"
    try:
        tasks = fetch_open_tasks(base_url)
    except HTTPError as error:
        sys.exit(f"Abgelehnt mit Status {error.code}. FOCUSLIST_USER und FOCUSLIST_PASSWORD prüfen.")
    except OSError as error:
        sys.exit(f"FocusList nicht erreichbar unter {base_url}: {error}")
    print(f"{len(tasks)} offene Aufgaben")
    for task in tasks:
        print(f"  {task['id']:>3}  {LABELS.get(task['priority'], task['priority']):<8} {task['title']}")


if __name__ == "__main__":
    main()
