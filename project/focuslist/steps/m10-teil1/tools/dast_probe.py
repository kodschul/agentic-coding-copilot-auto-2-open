"""Kleine DAST-Probe: schickt schlechte Eingaben an die laufende FocusList.

Aufruf: python tools/dast_probe.py [Adresse]
Anmeldung über die Umgebungsvariablen FOCUSLIST_USER und FOCUSLIST_PASSWORD.
Legt Testaufgaben an und löscht sie wieder.
"""
import json
import os
import sys
from urllib.error import HTTPError
from urllib.parse import urlencode
from urllib.request import HTTPCookieProcessor, Request, build_opener

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:5000"
SCRIPT = "<script>alert(1)</script>"
GUEST = build_opener(HTTPCookieProcessor())
USER = build_opener(HTTPCookieProcessor())


def send(path, data=None, method=None, browser=USER):
    body = urlencode(data).encode() if data else None
    try:
        with browser.open(Request(BASE + path, data=body, method=method), timeout=5) as response:
            return response.status, response.read().decode()
    except HTTPError as error:
        return error.code, error.read().decode()


def probe_guest():
    return send("/api/tasks", browser=GUEST)[0] == 401


def probe_script():
    _, html = send("/tasks", {"title": SCRIPT, "priority": "low"})
    return SCRIPT not in html


def probe_empty_title():
    status, _ = send("/tasks", {"title": "   ", "priority": "low"})
    return status == 400


def probe_unknown_priority():
    status, _ = send("/tasks", {"title": "Probe", "priority": "egal"})
    return status == 400


def probe_unknown_id():
    status, _ = send("/tasks/999999/delete", {"x": "1"})
    return status == 404


PROBES = [
    ("Ohne Anmeldung keine Daten", probe_guest),
    ("Script im Titel wird nicht ausgeführt", probe_script),
    ("Leerer Titel wird abgelehnt", probe_empty_title),
    ("Unbekannte Priorität wird abgelehnt", probe_unknown_priority),
    ("Unbekannte ID liefert 404", probe_unknown_id),
]


def main():
    try:
        status, _ = send("/login", {
            "name": os.environ.get("FOCUSLIST_USER", ""), "password": os.environ.get("FOCUSLIST_PASSWORD", "")})
        if status != 200:
            sys.exit("Anmeldung abgelehnt. FOCUSLIST_USER und FOCUSLIST_PASSWORD prüfen.")
        before = {t["id"] for t in json.loads(send("/api/tasks")[1])}
    except OSError as error:
        sys.exit(f"FocusList nicht erreichbar unter {BASE}: {error}")

    results = [(name, probe()) for name, probe in PROBES]
    for name, ok in results:
        print(f"{'OK    ' if ok else 'FEHLER'}  {name}")

    for task in json.loads(send("/api/tasks")[1]):
        if task["id"] not in before:
            send(f"/api/tasks/{task['id']}", method="DELETE")
    sys.exit(0 if all(ok for _, ok in results) else 1)


if __name__ == "__main__":
    main()
