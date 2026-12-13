"""REST-Controller für /api/tasks. Vertrag: docs/api.md"""
from flask import Blueprint, current_app, jsonify, request, url_for

from . import tasks as service

bp = Blueprint("api", __name__, url_prefix="/api/tasks")


def data_path():
    return current_app.config["DATA_PATH"]


def read_body():
    data = request.get_json(silent=True)
    return data if isinstance(data, dict) else {}


def error(status, *messages):
    return jsonify(errors=list(messages)), status


@bp.get("")
def list_all():
    status = request.args.get("status", "all")
    if status not in service.STATUSES:
        return error(400, "Unbekannter Status. Erlaubt: all, open, done.")
    return jsonify(service.list_tasks(data_path(), status))


@bp.post("")
def create():
    data = read_body()
    title, errors = service.validate(data.get("title"), data.get("priority", "medium"))
    if errors:
        return error(400, *errors)
    task = service.add_task(data_path(), title, data.get("priority", "medium"))
    return jsonify(task), 201, {"Location": url_for("api.get_one", task_id=task["id"])}


@bp.get("/<int:task_id>")
def get_one(task_id):
    task = service.get_task(data_path(), task_id)
    if task is None:
        return error(404, "Aufgabe nicht gefunden.")
    return jsonify(task)


@bp.put("/<int:task_id>")
def update(task_id):
    if service.get_task(data_path(), task_id) is None:
        return error(404, "Aufgabe nicht gefunden.")
    data = read_body()
    title, errors = service.validate(data.get("title"), data.get("priority"))
    if not isinstance(data.get("done"), bool):
        errors.append("done muss true oder false sein.")
    if errors:
        return error(400, *errors)
    task = service.update_task(data_path(), task_id, title=title, priority=data["priority"], done=data["done"])
    return jsonify(task)


@bp.delete("/<int:task_id>")
def delete(task_id):
    if not service.delete_task(data_path(), task_id):
        return error(404, "Aufgabe nicht gefunden.")
    return "", 204
