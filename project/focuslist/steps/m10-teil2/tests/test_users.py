import pytest

from focuslist.store import find_user, load_users

NEW = {"name": "carla", "password": "ein-langes-passwort", "role": "member"}


def test_admin_sieht_benutzer_und_link(client):
    html = client.get("/users").get_data(as_text=True)

    assert "anna" in html
    assert "ben" in html
    assert 'href="/users"' in client.get("/").get_data(as_text=True)


def test_mitglied_hat_keinen_zugriff(member, app):
    assert member.get("/users").status_code == 403
    assert member.post("/users", data=NEW).status_code == 403
    assert member.post("/users/ben/role", data={"role": "admin"}).status_code == 403
    assert 'href="/users"' not in member.get("/").get_data(as_text=True)
    assert find_user(app.config["USERS_PATH"], "ben")["role"] == "member"


def test_neuer_benutzer_kann_sich_anmelden(client, guest):
    html = client.post("/users", data=NEW, follow_redirects=True).get_data(as_text=True)

    assert "Benutzer „carla“ angelegt." in html
    login = guest.post("/login", data={"name": "carla", "password": NEW["password"]})
    assert login.location == "/"


@pytest.mark.parametrize("change", [{"name": "anna"}, {"name": "<b>x</b>"}, {"password": "kurz"}, {"role": "chef"}])
def test_ungueltiger_benutzer_wird_nicht_angelegt(client, app, change):
    response = client.post("/users", data=NEW | change)

    assert response.status_code == 400
    assert 'role="alert"' in response.get_data(as_text=True)
    assert len(load_users(app.config["USERS_PATH"])) == 2


def test_rolle_wirkt_sofort(client, member):
    client.post("/users/ben/role", data={"role": "admin"})

    assert member.get("/users").status_code == 200


def test_deaktivieren_und_aktivieren(client, member):
    html = client.post("/users/ben/deactivate", follow_redirects=True).get_data(as_text=True)
    assert "deaktiviert" in html
    assert member.get("/").location == "/login"

    client.post("/users/ben/activate")
    assert member.get("/").status_code == 200


@pytest.mark.parametrize("path, data", [("/users/anna/deactivate", {}), ("/users/anna/role", {"role": "member"})])
def test_letzter_admin_bleibt(client, app, path, data):
    response = client.post(path, data=data)

    assert response.status_code == 400
    assert "Der letzte aktive Admin bleibt Admin." in response.get_data(as_text=True)
    assert find_user(app.config["USERS_PATH"], "anna")["role"] == "admin"


def test_unbekannte_rolle_und_unbekannter_name(client):
    assert client.post("/users/ben/role", data={"role": "chef"}).status_code == 400
    assert client.post("/users/niemand/deactivate").status_code == 404
