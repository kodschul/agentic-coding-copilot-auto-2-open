from focuslist.store import load_tasks, save_tasks


def test_anlegen_speichert_aufgabe(client, app):
    response = client.post("/tasks", data={"title": "Bericht schreiben", "priority": "high"})

    assert response.status_code == 302
    task = load_tasks(app.config["DATA_PATH"])[-1]
    assert task == {"id": 4, "title": "Bericht schreiben", "priority": "high", "done": False}


def test_anlegen_in_leerer_liste_beginnt_bei_1(client, app):
    save_tasks(app.config["DATA_PATH"], [])

    client.post("/tasks", data={"title": "Erste", "priority": "low"})

    assert load_tasks(app.config["DATA_PATH"])[0]["id"] == 1


def test_anlegen_ohne_datei_legt_datei_an(client, app):
    app.config["DATA_PATH"].unlink()

    client.post("/tasks", data={"title": "Erste", "priority": "low"})

    assert len(load_tasks(app.config["DATA_PATH"])) == 1


def test_erledigt_setzt_done(client, app):
    response = client.post("/tasks/1/complete")

    assert response.status_code == 302
    assert load_tasks(app.config["DATA_PATH"])[0]["done"] is True


def test_erledigt_unbekannte_id_liefert_404(client):
    response = client.post("/tasks/999/complete")

    assert response.status_code == 404
