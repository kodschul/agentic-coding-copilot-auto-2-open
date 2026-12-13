"""agentStop-Hook: startet das Quality Gate, wenn der Agent fertig ist.

Bei Rot bekommt der Agent die Ausgabe als neuen Auftrag und arbeitet weiter.
"""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def main():
    event = json.loads(sys.stdin.read() or "{}")
    if event.get("stop_hook_active"):
        # Der Agent hat schon eine Runde nachgebessert: nicht endlos wiederholen
        print("{}")
        return
    result = subprocess.run([sys.executable, "tools/gate.py"], cwd=ROOT, capture_output=True, text=True)
    if result.returncode == 0:
        print("{}")
        return
    output = "\n".join((result.stdout + result.stderr).splitlines()[-30:])
    reason = f"Das Quality Gate ist rot. Ursache im Code beheben, Tests nicht abschwächen.\n\n{output}"
    print(json.dumps({"decision": "block", "reason": reason}))


if __name__ == "__main__":
    main()
