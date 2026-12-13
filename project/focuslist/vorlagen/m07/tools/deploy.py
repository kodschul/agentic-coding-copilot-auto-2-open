"""Liefert die FocusList auf die lokale Staging-Umgebung aus.

Aufruf: python tools/deploy.py staging
Reihenfolge: alte App stoppen, Daten sichern, kopieren, starten, prüfen, protokollieren.
"""
import csv
import os
import shutil
import signal
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parent.parent
TARGET = Path.home() / "kurs" / "staging"
PID_FILE = TARGET / "app.pid"
LOG = ROOT / "deployments.csv"
FIELDS = ["id", "changed_at", "deployed_at", "result", "recovered_at", "kind"]
PORT = 5050
URL = f"http://127.0.0.1:{PORT}/"


def now():
    return datetime.now().isoformat(timespec="seconds")


def status():
    """Statuscode der Startseite, None ohne Antwort."""
    try:
        with urlopen(URL, timeout=2) as response:
            return response.status
    except HTTPError as error:
        return error.code
    except OSError:
        return None


def wait_for(expected, seconds=10):
    end = time.monotonic() + seconds
    while time.monotonic() < end:
        if status() == expected:
            return True
        time.sleep(0.5)
    return False


def stop():
    if status() is not None:
        if not PID_FILE.exists():
            sys.exit(f"Port {PORT} ist von einem anderen Programm belegt.")
        os.kill(int(PID_FILE.read_text()), signal.SIGTERM)
        wait_for(None)
    PID_FILE.unlink(missing_ok=True)


def backup():
    """Sichert die Staging-Daten mit dem PowerShell-Skript, ohne PowerShell mit Python."""
    for source in (TARGET / "data").glob("*.json"):
        target = TARGET / "backups"
        if shutil.which("pwsh"):
            script = ROOT / "scripts" / "backup-tasks.ps1"
            subprocess.run(["pwsh", "-NoProfile", "-File", script, "-Source", source, "-Target", target], check=True)
        else:
            target.mkdir(exist_ok=True)
            print(shutil.copy(source, target / f"{source.stem}-{datetime.now():%Y%m%d-%H%M%S}.json"))


def copy_app():
    for folder in ("focuslist", "static"):
        shutil.rmtree(TARGET / folder, ignore_errors=True)
        shutil.copytree(ROOT / folder, TARGET / folder, ignore=shutil.ignore_patterns("__pycache__"))
    (TARGET / "data").mkdir(exist_ok=True)
    for source in (ROOT / "data").glob("*.json"):
        # Vorhandene Staging-Daten bleiben erhalten
        if source.name != "viele.json" and not (TARGET / "data" / source.name).exists():
            shutil.copy(source, TARGET / "data")


def start():
    command = [sys.executable, "-m", "flask", "--app", "focuslist", "run", "--port", str(PORT)]
    options = {"creationflags": 0x208} if os.name == "nt" else {"start_new_session": True}
    with open(TARGET / "app.log", "w", encoding="utf-8") as log:
        process = subprocess.Popen(command, cwd=TARGET, stdin=subprocess.DEVNULL, stdout=log, stderr=log, **options)
    PID_FILE.write_text(str(process.pid))


def write_log(ok):
    rows = list(csv.DictReader(LOG.open(encoding="utf-8"))) if LOG.exists() else []
    changed = max(p.stat().st_mtime for p in (ROOT / "focuslist").rglob("*") if p.suffix in (".py", ".html"))
    repairs = bool(rows) and rows[-1]["result"] == "failed"
    rows.append({
        "id": len(rows) + 1,
        "changed_at": datetime.fromtimestamp(changed).isoformat(timespec="seconds"),
        "deployed_at": now(),
        "result": "ok" if ok else "failed",
        "recovered_at": "",
        "kind": "fix" if repairs else "feature",
    })
    if ok:
        for row in rows:
            if row["result"] == "failed" and not row["recovered_at"]:
                row["recovered_at"] = now()
    with LOG.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, FIELDS)
        writer.writeheader()
        writer.writerows(rows)


def main():
    sys.stdout.reconfigure(line_buffering=True)
    if sys.argv[1:] != ["staging"]:
        sys.exit("Aufruf: python tools/deploy.py staging")
    TARGET.mkdir(parents=True, exist_ok=True)
    print("1/4 Alte App stoppen")
    stop()
    print("2/4 Daten sichern")
    backup()
    print("3/4 App kopieren und starten")
    copy_app()
    start()
    print("4/4 App prüfen")
    ok = wait_for(200)
    write_log(ok)
    if not ok:
        sys.exit(f"Deploy fehlgeschlagen. Details: {TARGET / 'app.log'}")
    print(f"Deploy ok: {URL}")


if __name__ == "__main__":
    main()
