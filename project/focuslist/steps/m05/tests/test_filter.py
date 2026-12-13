def test_filter_open_zeigt_nur_offene(client):
    html = client.get("/?status=open").get_data(as_text=True)

    assert "Kursunterlagen lesen" in html
    assert "Agent-Modus testen" not in html


def test_filter_done_zeigt_nur_erledigte(client):
    html = client.get("/?status=done").get_data(as_text=True)

    assert "Agent-Modus testen" in html
    assert "Kursunterlagen lesen" not in html


def test_filter_ohne_treffer_zeigt_hinweis(client):
    client.post("/tasks/3/delete")

    html = client.get("/?status=done").get_data(as_text=True)

    assert "Keine Aufgaben vorhanden." in html


def test_zaehler_zeigt_offene_aufgaben(client):
    client.post("/tasks/1/complete")

    html = client.get("/").get_data(as_text=True)

    assert "1 offene Aufgaben" in html
