import pytest

from focuslist.store import load_tasks

TITLE_EMPTY = "Der Titel darf nicht leer sein."
TITLE_LONG = "Der Titel darf höchstens 100 Zeichen lang sein."
PRIORITY = "Die Priorität muss niedrig, mittel oder hoch sein."


@pytest.mark.parametrize("query, ids", [("", [1, 2, 3]), ("?status=all", [1, 2, 3]), ("?status=open", [1, 2]), ("?status=done", [3])])
def test_liste_mit_filter(client, query, ids):
    response = client.get(f"/api/tasks{query}")

    assert response.status_code == 200
    assert [t["id"] for t in response.get_json()] == ids


def test_liste_unbekannter_status_liefert_400(client):
    response = client.get("/api/tasks?status=egal")

    assert response.status_code == 400
    assert "Unbekannter Status" in response.get_json()["errors"][0]


def test_anlegen_liefert_201_und_location(client):
    response = client.post("/api/tasks", json={"title": "  Bericht schreiben ", "priority": "high"})

    assert response.status_code == 201
    assert response.headers["Location"] == "/api/tasks/4"
    assert response.get_json() == {"id": 4, "title": "Bericht schreiben", "priority": "high", "done": False}


def test_anlegen_ohne_prioritaet_nimmt_mittel(client):
    response = client.post("/api/tasks", json={"title": "Test"})

    assert response.get_json()["priority"] == "medium"


# Dieselben Regelfälle wie in cross-language/TaskRulesTest.java
@pytest.mark.parametrize("title, priority, errors", [
    ("   ", "low", [TITLE_EMPTY]),
    (None, "low", [TITLE_EMPTY]),
    ("x" * 101, "low", [TITLE_LONG]),
    ("Test", "dringend", [PRIORITY]),
    ("Test", None, [PRIORITY]),
])
def test_regelverstoss_liefert_400_und_speichert_nicht(client, app, title, priority, errors):
    response = client.post("/api/tasks", json={"title": title, "priority": priority})

    assert response.status_code == 400
    assert response.get_json() == {"errors": errors}
    assert len(load_tasks(app.config["DATA_PATH"])) == 3


def test_titel_mit_100_zeichen_ist_erlaubt(client):
    response = client.post("/api/tasks", json={"title": "x" * 100, "priority": "low"})

    assert response.status_code == 201


def test_kein_json_liefert_400(client):
    response = client.post("/api/tasks", data="kein json")

    assert response.status_code == 400


def test_einzelne_aufgabe(client):
    response = client.get("/api/tasks/2")

    assert response.get_json()["title"] == "Tailwind ausprobieren"


def test_aendern_ersetzt_felder(client):
    response = client.put("/api/tasks/2", json={"title": "Tailwind v4", "priority": "low", "done": True})

    assert response.status_code == 200
    assert client.get("/api/tasks/2").get_json() == {"id": 2, "title": "Tailwind v4", "priority": "low", "done": True}


def test_aendern_mit_falschen_werten_liefert_400(client):
    response = client.put("/api/tasks/2", json={"title": "", "priority": "low", "done": "ja"})

    assert response.status_code == 400
    assert response.get_json()["errors"] == [TITLE_EMPTY, "done muss true oder false sein."]


def test_loeschen_liefert_204(client):
    response = client.delete("/api/tasks/2")

    assert response.status_code == 204
    assert client.get("/api/tasks/2").status_code == 404


@pytest.mark.parametrize("method", ["get", "put", "delete"])
def test_unbekannte_id_liefert_404(client, method):
    response = getattr(client, method)("/api/tasks/999")

    assert response.status_code == 404
    assert response.get_json() == {"errors": ["Aufgabe nicht gefunden."]}
