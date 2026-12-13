"""Anmeldung: Login, Logout und Schutz aller Seiten."""
import click
from flask import Blueprint, current_app, flash, g, jsonify, redirect, render_template, request, session, url_for

from . import users as service

bp = Blueprint("auth", __name__, cli_group=None)

# Nur diese Endpunkte sind ohne Anmeldung erreichbar
PUBLIC = ("static", "auth.login", "auth.login_submit")


def users_path():
    return current_app.config["USERS_PATH"]


def current_user():
    if "user" in session:
        return service.get_active_user(users_path(), session["user"])
    # Programme melden sich an der API mit Name und Passwort an (HTTP Basic)
    if request.path.startswith("/api/") and request.authorization:
        return service.authenticate(users_path(), request.authorization.username, request.authorization.password)
    return None


@bp.before_app_request
def require_login():
    if request.endpoint in PUBLIC:
        return None
    g.user = current_user()
    if g.user:
        return None
    if request.path.startswith("/api/"):
        return jsonify(errors=["Anmeldung erforderlich."]), 401
    return redirect(url_for("auth.login"))


@bp.get("/login")
def login():
    return render_template("login.html")


@bp.post("/login")
def login_submit():
    user = service.authenticate(users_path(), request.form.get("name"), request.form.get("password"))
    if user is None:
        return render_template("login.html", error="Name oder Passwort ist falsch."), 401
    session.clear()
    session["user"] = user["name"]
    return redirect(url_for("tasks.index"))


@bp.post("/logout")
def logout():
    session.clear()
    flash("Abgemeldet.")
    return redirect(url_for("auth.login"))


@bp.cli.command("create-user")
@click.argument("name")
@click.option("--role", default="member", help="admin oder member")
@click.password_option("--password", prompt="Passwort", confirmation_prompt="Passwort wiederholen")
def create_user(name, role, password):
    """Legt einen Benutzer an, zum Beispiel den ersten Admin."""
    errors = service.validate(users_path(), name, password, role)
    if errors:
        raise click.ClickException(" ".join(errors))
    service.add_user(users_path(), name, password, role)
    click.echo(f"Benutzer {name} ({role}) angelegt.")
