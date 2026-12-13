import pytest

from focuslist.store import save_tasks


@pytest.fixture
def many(app):
    tasks = [{"id": i, "title": f"Aufgabe {i:03}", "priority": "low", "done": False} for i in range(1, 121)]
    save_tasks(app.config["DATA_PATH"], tasks)


def test_erste_seite_zeigt_50_aufgaben(client, many):
    html = client.get("/").get_data(as_text=True)

    assert "Aufgabe 050" in html
    assert "Aufgabe 051" not in html
    assert "Seite 1 von 3" in html
    assert "120 Aufgaben" in html


def test_letzte_seite_zeigt_den_rest(client, many):
    html = client.get("/?page=3").get_data(as_text=True)

    assert "Aufgabe 120" in html
    assert "Weiter" not in html


@pytest.mark.parametrize("page, shown", [("0", "Seite 1 von 3"), ("99", "Seite 3 von 3"), ("abc", "Seite 1 von 3")])
def test_ungueltige_seite_wird_korrigiert(client, many, page, shown):
    assert shown in client.get(f"/?page={page}").get_data(as_text=True)


def test_wenige_aufgaben_ohne_seitenzahlen(client):
    assert "Seite 1" not in client.get("/").get_data(as_text=True)


def test_unbekannter_filter_zeigt_alle(client):
    assert "3 Aufgaben" in client.get("/?status=egal").get_data(as_text=True)
