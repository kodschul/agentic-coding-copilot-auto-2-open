import pytest

from focuslist import create_app
from focuslist.store import load_tasks

SCRIPT = "<script>alert(1)</script>"


def test_script_im_titel_erscheint_als_text(client):
    html = client.post("/tasks", data={"title": SCRIPT, "priority": "low"}, follow_redirects=True).get_data(as_text=True)

    assert SCRIPT not in html
    assert html.count("&lt;script&gt;") == 2  # Hinweis und Liste


def test_adresse_schleust_kein_html_ein(client):
    html = client.get("/", query_string={"created": SCRIPT}).get_data(as_text=True)

    assert SCRIPT not in html


@pytest.mark.parametrize("title, priority", [("", "low"), ("   ", "low"), ("x" * 101, "low"), ("Test", "egal")])
def test_formular_lehnt_regelverstoss_ab(client, app, title, priority):
    response = client.post("/tasks", data={"title": title, "priority": priority})

    assert response.status_code == 400
    assert 'role="alert"' in response.get_data(as_text=True)
    assert len(load_tasks(app.config["DATA_PATH"])) == 3


def test_formular_behaelt_eingabe_bei_fehler(client):
    response = client.post("/tasks", data={"title": "x" * 101, "priority": "low"})

    assert f'value="{"x" * 101}"' in response.get_data(as_text=True)


def test_schluessel_kommt_aus_der_umgebung(monkeypatch, tmp_path):
    monkeypatch.setenv("FOCUSLIST_SECRET", "aus-der-umgebung")

    assert create_app(tmp_path / "tasks.json").secret_key == "aus-der-umgebung"


def test_ohne_umgebung_gibt_es_kein_festes_secret(monkeypatch, tmp_path):
    monkeypatch.delenv("FOCUSLIST_SECRET", raising=False)

    assert create_app(tmp_path / "a.json").secret_key != create_app(tmp_path / "b.json").secret_key
