import shutil
from pathlib import Path

import pytest
from werkzeug.security import generate_password_hash

from focuslist import create_app
from focuslist.store import save_users

# Eigene Beispieldaten: Änderungen im Browser machen die Tests nicht rot
SEED = Path(__file__).with_name("tasks.json")
PASSWORD = "nur-fuer-tests"
# Nur eine Runde: schnell genug für viele Tests, nie in der App verwenden
PASSWORD_HASH = generate_password_hash(PASSWORD, method="pbkdf2:sha256:1")


@pytest.fixture
def app(tmp_path):
    # Jeder Test bekommt eine eigene Kopie der Beispieldaten und zwei Benutzer
    data_path = tmp_path / "tasks.json"
    shutil.copy(SEED, data_path)
    app = create_app(data_path)
    app.config["TESTING"] = True
    save_users(app.config["USERS_PATH"], [
        {"name": "anna", "role": "admin", "active": True, "password_hash": PASSWORD_HASH},
        {"name": "ben", "role": "member", "active": True, "password_hash": PASSWORD_HASH},
    ])
    return app


def logged_in(app, name):
    client = app.test_client()
    client.post("/login", data={"name": name, "password": PASSWORD})
    return client


@pytest.fixture
def client(app):
    """Angemeldet als Admin anna."""
    return logged_in(app, "anna")


@pytest.fixture
def member(app):
    """Angemeldet als Mitglied ben."""
    return logged_in(app, "ben")


@pytest.fixture
def guest(app):
    """Nicht angemeldet."""
    return app.test_client()
