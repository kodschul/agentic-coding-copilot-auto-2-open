"""Repository: nur hier wird die JSON-Datei gelesen und geschrieben."""
import json
from pathlib import Path


def load_tasks(path):
    path = Path(path)
    if not path.exists():
        return []
    return json.loads(path.read_text(encoding="utf-8"))


def save_tasks(path, tasks):
    text = json.dumps(tasks, ensure_ascii=False, indent=2)
    Path(path).write_text(text + "\n", encoding="utf-8")


def find_task(path, task_id):
    return next((t for t in load_tasks(path) if t["id"] == task_id), None)


def replace_task(path, task):
    save_tasks(path, [task if t["id"] == task["id"] else t for t in load_tasks(path)])


def remove_task(path, task_id):
    save_tasks(path, [t for t in load_tasks(path) if t["id"] != task_id])
