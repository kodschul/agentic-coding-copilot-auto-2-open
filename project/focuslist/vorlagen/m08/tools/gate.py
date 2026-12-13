"""Quality Gate: Tests mit Coverage-Grenze und Sicherheits-Scan.

Aufruf: python tools/gate.py
Ende mit 0 = grün, 1 = rot. Läuft im Hook, beim Agenten release und in der Pipeline.
"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MIN_COVERAGE = 90
CHECKS = [
    ("Tests und Coverage", ["pytest", "-q", "--cov=focuslist", f"--cov-fail-under={MIN_COVERAGE}"]),
    # LÜCKE: zweite Prüfung „Sicherheits-Scan“ mit bandit, Befehl aus Lab 6.1
]


def project_python():
    """Python aus .venv, sonst das aktuelle. Hooks starten ohne aktive Umgebung."""
    for path in (ROOT / ".venv/bin/python", ROOT / ".venv/Scripts/python.exe"):
        if path.exists():
            return str(path)
    return sys.executable


def main():
    python = project_python()
    red = 0
    for name, command in CHECKS:
        result = subprocess.run([python, "-m", *command], cwd=ROOT, capture_output=True, text=True)
        ok = result.returncode == 0
        print(f"{'OK    ' if ok else 'FEHLER'}  {name}")
        if not ok:
            red = 1
            print(result.stdout + result.stderr)
    sys.exit(red)


if __name__ == "__main__":
    main()
