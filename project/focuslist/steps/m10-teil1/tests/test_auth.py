import pytest
from conftest import PASSWORD

from focuslist.store import load_users, save_users
from focuslist.users import authenticate


def test_login_fuehrt_zur_aufgabenliste(guest):
    response = guest.post("/login", data={"name": "anna", "password": PASSWORD}, follow_redirects=True)

    html = response.get_data(as_text=True)
    assert "Meine Aufgaben" in html
    assert "anna" in html


def test_login_seite_zeigt_formular(guest):
    html = guest.get("/login").get_data(as_text=True)

    assert 'type="password"' in html
    assert "Abmelden" not in html


@pytest.mark.parametrize("name, password", [("anna", "falsch"), ("niemand", PASSWORD), ("anna", ""), ("", "")])
def test_falsche_anmeldung_zeigt_immer_dieselbe_meldung(guest, name, password):
    response = guest.post("/login", data={"name": name, "password": password})

    assert response.status_code == 401
    assert "Name oder Passwort ist falsch." in response.get_data(as_text=True)


@pytest.mark.parametrize("path", ["/", "/tasks/1/edit", "/gibt-es-nicht"])
def test_seiten_ohne_anmeldung_fuehren_zum_login(guest, path):
    response = guest.get(path)

    assert response.status_code == 302
    assert response.location == "/login"


def test_loeschen_ohne_anmeldung_aendert_nichts(guest, client):
    guest.post("/tasks/1/delete")

    assert client.get("/api/tasks/1").status_code == 200


def test_logout_beendet_die_sitzung(client):
    client.post("/logout")

    assert client.get("/").location == "/login"


def test_deaktivierter_benutzer_verliert_sofort_den_zugriff(member, app):
    path = app.config["USERS_PATH"]
    users = load_users(path)
    users[1]["active"] = False
    save_users(path, users)

    assert member.get("/").location == "/login"
    assert authenticate(path, "ben", PASSWORD) is None


def test_api_ohne_anmeldung_liefert_401(guest):
    response = guest.get("/api/tasks")

    assert response.status_code == 401
    assert response.get_json() == {"errors": ["Anmeldung erforderlich."]}


def test_api_mit_name_und_passwort(guest):
    assert guest.get("/api/tasks", auth=("ben", PASSWORD)).status_code == 200
    assert guest.get("/api/tasks", auth=("ben", "falsch")).status_code == 401


def test_create_user_speichert_nur_den_hash(app):
    runner = app.test_cli_runner()

    result = runner.invoke(args=["create-user", "carla", "--role", "admin", "--password", "ein-langes-passwort"])

    path = app.config["USERS_PATH"]
    assert "Benutzer carla (admin) angelegt." in result.output
    assert "ein-langes-passwort" not in path.read_text(encoding="utf-8")
    assert authenticate(path, "carla", "ein-langes-passwort")["role"] == "admin"


@pytest.mark.parametrize("name, password, role, message", [
    ("ab", "lang-genug-123", "member", "3 bis 30 Zeichen"),
    ("anna", "lang-genug-123", "member", "schon vergeben"),
    ("carla", "x" * 9, "member", "mindestens 10 Zeichen"),
    ("carla", "lang-genug-123", "chef", "admin oder member"),
])
def test_create_user_lehnt_regelverstoss_ab(app, name, password, role, message):
    result = app.test_cli_runner().invoke(args=["create-user", name, "--role", role, "--password", password])

    assert result.exit_code == 1
    assert message in result.output
    assert len(load_users(app.config["USERS_PATH"])) == 2
