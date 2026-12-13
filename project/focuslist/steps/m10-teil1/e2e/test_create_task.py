"""E2E-Test: ein echter Browser bedient die FocusList.

Aufruf: python -m pytest e2e
"""
import re
import shutil
import threading
from pathlib import Path

import pytest
from playwright.sync_api import expect
from werkzeug.security import generate_password_hash
from werkzeug.serving import make_server

from focuslist import create_app
from focuslist.store import save_users

ROOT = Path(__file__).resolve().parent.parent
PASSWORD = "nur-fuer-tests"


@pytest.fixture
def url(tmp_path):
    """Startet die App mit einer Kopie der Beispieldaten auf einem freien Port."""
    data_path = shutil.copy(ROOT / "tests" / "tasks.json", tmp_path / "tasks.json")
    app = create_app(data_path)
    save_users(app.config["USERS_PATH"], [
        {"name": "anna", "role": "admin", "active": True, "password_hash": generate_password_hash(PASSWORD)}])
    server = make_server("127.0.0.1", 0, app, threaded=True)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    yield f"http://127.0.0.1:{server.port}"
    server.shutdown()


@pytest.fixture
def browser_context_args():
    # Handybreite
    return {"viewport": {"width": 375, "height": 800}}


def login(page, url):
    page.goto(url)
    page.get_by_label("Name").fill("anna")
    page.get_by_label("Passwort").fill(PASSWORD)
    page.get_by_role("button", name="Anmelden").click()


def test_aufgabe_anlegen_und_erledigen(page, url):
    login(page, url)
    page.get_by_label("Titel").fill("E2E-Aufgabe")
    page.get_by_label("Priorität").select_option("high")
    page.get_by_role("button", name="Hinzufügen").click()

    expect(page.get_by_text("Aufgabe „E2E-Aufgabe“ angelegt.")).to_be_visible()
    expect(page.get_by_text("3 offene Aufgaben")).to_be_visible()

    entry = page.get_by_role("listitem").filter(has_text="E2E-Aufgabe")
    entry.get_by_role("button", name="Erledigt").click()

    expect(entry.get_by_text(re.compile("erledigt"))).to_be_visible()
    expect(page.get_by_text("2 offene Aufgaben")).to_be_visible()


def test_startseite_passt_auf_das_handy(page, url):
    login(page, url)
    expect(page.get_by_role("heading", name="Meine Aufgaben")).to_be_visible()

    assert page.evaluate("document.documentElement.scrollWidth") <= 375
