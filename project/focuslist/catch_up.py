"""Stellt einen Stand der FocusList her oder kopiert die Vorlagen eines Moduls.

Stand herstellen (Modul, mit dem es weitergeht):
    python3 catch_up.py m06 ~/kurs/focuslist-m06
    Erlaubt: m02 bis m10, m10-teil2 (nach der Anmeldung) und final (fertige App)

Vorlagen mit Lücken in den eigenen Projektordner kopieren, vorhandene Dateien bleiben:
    python3 catch_up.py vorlagen m05 ~/kurs/focuslist
"""
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
STEPS = ["m02", "m03", "m04", "m05", "m06", "m07", "m08", "m09", "m10-teil1", "m10-teil2"]
REMOVED = "_entfernt.txt"


def stop(message):
    sys.exit(f"Fehler: {message}\n{__doc__}")


def copy_files(source, target, overwrite=True):
    """Kopiert alle Dateien und gibt die Pfade der neuen Dateien zurück."""
    copied = []
    for path in sorted(source.rglob("*")):
        rel = path.relative_to(source)
        if path.is_dir() or path.name in (REMOVED, ".DS_Store") or "__pycache__" in rel.parts:
            continue
        if not overwrite and (target / rel).exists():
            print(f"  vorhanden, nicht ersetzt: {rel.as_posix()}")
            continue
        (target / rel).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(path, target / rel)
        copied.append(rel.as_posix())
    return copied


def remove_files(step, target):
    if (step / REMOVED).exists():
        for line in (step / REMOVED).read_text(encoding="utf-8").splitlines():
            if line and not line.startswith("#"):
                path = target / line
                path.unlink(missing_ok=True)
                # Ordner entfernen, die dadurch leer sind
                for folder in path.parents:
                    if folder == target or not folder.is_dir() or any(folder.iterdir()):
                        break
                    folder.rmdir()


def templates(module, folder):
    source, target = HERE / "vorlagen" / module, Path(folder).expanduser().resolve()
    if not source.is_dir():
        stop(f"Für {module} gibt es keine Vorlagen.")
    if not (target / "focuslist").is_dir():
        stop(f"{target} ist kein FocusList-Projekt.")
    for path in copy_files(source, target, overwrite=False):
        print(f"  neu: {path}")


def build(module, folder):
    # Alle Schritte vor dem Modul, mit dem es weitergeht
    if module == "final":
        steps = STEPS
    elif module == "m10":
        steps = STEPS[:STEPS.index("m10-teil1")]
    elif module in STEPS and module != "m10-teil1":
        steps = STEPS[:STEPS.index(module)]
    else:
        stop(f"Unbekanntes Modul: {module}")
    target = Path(folder).expanduser().resolve()
    if target.exists() and any(target.iterdir()):
        stop(f"{target} ist nicht leer. Bitte einen neuen Ordner angeben.")
    copy_files(HERE / "start", target)
    for step in steps:
        copy_files(HERE / "steps" / step, target)
        remove_files(HERE / "steps" / step, target)
    print(f"FocusList für {module} erstellt in {target}")
    print("Weiter mit den Schritten unter „Start“ in README.md.")


def main():
    args = sys.argv[1:]
    if len(args) == 3 and args[0] == "vorlagen":
        templates(args[1], args[2])
    elif len(args) == 2:
        build(*args)
    else:
        stop("Modul oder Zielordner fehlt.")


if __name__ == "__main__":
    main()
