"""Controller für die Webseiten. Die JSON-API liegt in api.py."""
from flask import Blueprint, abort, current_app, flash, redirect, render_template, request, url_for

from . import tasks as service

bp = Blueprint("tasks", __name__)


def data_path():
    return current_app.config["DATA_PATH"]


def render_index(status="all", page=1, errors=(), form=None):
    tasks = service.list_tasks(data_path(), status)
    items, page, pages = service.paginate(tasks, page)
    return render_template(
        "index.html", tasks=items, total=len(tasks), status=status, page=page, pages=pages,
        open_count=service.count_open(data_path()), errors=errors, form=form or {},
    )


@bp.get("/")
def index():
    status = request.args.get("status", "all")
    if status not in service.STATUSES:
        status = "all"
    return render_index(status, request.args.get("page", 1, type=int))


@bp.post("/tasks")
def create():
    priority = request.form.get("priority", "medium")
    title, errors = service.validate(request.form.get("title"), priority)
    if errors:
        return render_index(errors=errors, form=request.form), 400
    service.add_task(data_path(), title, priority)
    flash(f"Aufgabe „{title}“ angelegt.")
    return redirect(url_for("tasks.index"))


@bp.get("/tasks/<int:task_id>/edit")
def edit(task_id):
    task = service.get_task(data_path(), task_id)
    if task is None:
        abort(404)
    return render_template("edit.html", task=task, form=task, errors=())


@bp.post("/tasks/<int:task_id>/edit")
def save(task_id):
    task = service.get_task(data_path(), task_id)
    if task is None:
        abort(404)
    priority = request.form.get("priority")
    title, errors = service.validate(request.form.get("title"), priority)
    if errors:
        return render_template("edit.html", task=task, form=request.form, errors=errors), 400
    service.update_task(data_path(), task_id, title=title, priority=priority)
    flash(f"Aufgabe „{title}“ gespeichert.")
    return redirect(url_for("tasks.index"))


@bp.post("/tasks/<int:task_id>/complete")
def complete(task_id):
    if not service.complete_task(data_path(), task_id):
        abort(404)
    flash("Aufgabe erledigt.")
    return redirect(url_for("tasks.index"))


@bp.post("/tasks/<int:task_id>/delete")
def delete(task_id):
    if not service.delete_task(data_path(), task_id):
        abort(404)
    flash("Aufgabe gelöscht.")
    return redirect(url_for("tasks.index"))
