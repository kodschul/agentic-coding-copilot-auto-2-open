"""Service: Fachlogik und Regeln für Aufgaben."""
from .store import find_task, load_tasks, remove_task, replace_task, save_tasks

PRIORITIES = ("low", "medium", "high")
STATUSES = ("all", "open", "done")
MAX_TITLE = 100
PAGE_SIZE = 50


def validate(title, priority):
    """Gibt den bereinigten Titel und eine Liste der Regelverstöße zurück."""
    title = title.strip() if isinstance(title, str) else ""
    errors = []
    if not title:
        errors.append("Der Titel darf nicht leer sein.")
    elif len(title) > MAX_TITLE:
        errors.append(f"Der Titel darf höchstens {MAX_TITLE} Zeichen lang sein.")
    if priority not in PRIORITIES:
        errors.append("Die Priorität muss niedrig, mittel oder hoch sein.")
    return title, errors


def list_tasks(path, status="all"):
    tasks = load_tasks(path)
    if status == "open":
        return [t for t in tasks if not t["done"]]
    if status == "done":
        return [t for t in tasks if t["done"]]
    return tasks


def count_open(path):
    return len(list_tasks(path, "open"))


def paginate(tasks, page):
    """Gibt die Aufgaben einer Seite, die gültige Seitenzahl und die Anzahl der Seiten zurück."""
    pages = max(1, -(-len(tasks) // PAGE_SIZE))
    page = min(max(page, 1), pages)
    start = (page - 1) * PAGE_SIZE
    return tasks[start:start + PAGE_SIZE], page, pages


def next_id(tasks):
    return max((t["id"] for t in tasks), default=0) + 1


def get_task(path, task_id):
    return find_task(path, task_id)


def add_task(path, title, priority):
    tasks = load_tasks(path)
    task = {"id": next_id(tasks), "title": title, "priority": priority, "done": False}
    save_tasks(path, tasks + [task])
    return task


def update_task(path, task_id, **changes):
    """Ändert nur die genannten Felder. Unbekannte ID: None."""
    task = find_task(path, task_id)
    if task is None:
        return None
    task.update(changes)
    replace_task(path, task)
    return task


def complete_task(path, task_id):
    return update_task(path, task_id, done=True) is not None


def delete_task(path, task_id):
    if find_task(path, task_id) is None:
        return False
    remove_task(path, task_id)
    return True
