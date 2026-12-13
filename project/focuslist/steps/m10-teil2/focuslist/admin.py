"""Controller für die Benutzerverwaltung. Nur für die Rolle admin."""
from flask import Blueprint, abort, current_app, flash, g, redirect, render_template, request, url_for

from . import users as service

bp = Blueprint("admin", __name__, url_prefix="/users")


def users_path():
    return current_app.config["USERS_PATH"]


@bp.before_request
def require_admin():
    if g.user["role"] != "admin":
        abort(403)


def render_users(errors=(), form=None):
    return render_template("users.html", users=service.list_users(users_path()), errors=errors, form=form or {})


@bp.get("")
def index():
    return render_users()


@bp.post("")
def create():
    name, password, role = (request.form.get(key) for key in ("name", "password", "role"))
    errors = service.validate(users_path(), name, password, role)
    if errors:
        return render_users(errors, request.form), 400
    service.add_user(users_path(), name, password, role)
    flash(f"Benutzer „{name}“ angelegt.")
    return redirect(url_for("admin.index"))


def change(name, **changes):
    if service.get_user(users_path(), name) is None:
        abort(404)
    error = service.update_user(users_path(), name, **changes)
    if error:
        return render_users([error]), 400
    flash(f"Benutzer „{name}“ geändert.")
    return redirect(url_for("admin.index"))


@bp.post("/<name>/role")
def set_role(name):
    return change(name, role=request.form.get("role"))


@bp.post("/<name>/deactivate")
def deactivate(name):
    return change(name, active=False)


@bp.post("/<name>/activate")
def activate(name):
    return change(name, active=True)
