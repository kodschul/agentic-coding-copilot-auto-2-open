"""FocusList – Flask-App für persönliche Aufgaben."""
import os
import secrets
from pathlib import Path

from flask import Flask

# Projektordner (eine Ebene über dem Paket)
ROOT = Path(__file__).resolve().parent.parent


def create_app(data_path=None, users_path=None):
    app = Flask(__name__, static_folder=str(ROOT / "static"))
    app.config["DATA_PATH"] = Path(data_path) if data_path else ROOT / "data" / "tasks.json"
    app.config["USERS_PATH"] = Path(users_path) if users_path else app.config["DATA_PATH"].with_name("users.json")
    # Fremde Seiten können keine Formulare mit der Sitzung des Benutzers absenden
    app.config["SESSION_COOKIE_SAMESITE"] = "Lax"
    # Schlüssel aus der Umgebung (.env), sonst ein zufälliger pro Start
    app.secret_key = os.environ.get("FOCUSLIST_SECRET") or secrets.token_hex(32)

    from . import admin, api, auth, routes

    app.register_blueprint(auth.bp)
    app.register_blueprint(admin.bp)
    app.register_blueprint(routes.bp)
    app.register_blueprint(api.bp)
    return app
