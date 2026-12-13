"""Repository: nur hier werden die JSON-Dateien gelesen und geschrieben."""
import json
from pathlib import Path


def read_json(path):
    path = Path(path)
    if not path.exists():
        return []
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path, items):
    text = json.dumps(items, ensure_ascii=False, indent=2)
    Path(path).write_text(text + "\n", encoding="utf-8")


def load_tasks(path):
    return read_json(path)


def save_tasks(path, tasks):
    write_json(path, tasks)


def find_task(path, task_id):
    return next((t for t in load_tasks(path) if t["id"] == task_id), None)


def replace_task(path, task):
    save_tasks(path, [task if t["id"] == task["id"] else t for t in load_tasks(path)])


def remove_task(path, task_id):
    save_tasks(path, [t for t in load_tasks(path) if t["id"] != task_id])


def load_users(path):
    return read_json(path)


def save_users(path, users):
    write_json(path, users)


def find_user(path, name):
    return next((u for u in load_users(path) if u["name"] == name), None)
