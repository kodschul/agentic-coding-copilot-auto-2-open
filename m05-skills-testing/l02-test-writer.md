# Lab 5.2: Skill `test-writer` und Coverage

**Leitfragen:**

<details>
<summary>Was unterscheidet einen nützlichen Test von einem, der nur grün ist?</summary>

Ein nützlicher Test wird rot, sobald das geprüfte Verhalten kaputtgeht. Wer nur prüft, ob die Seite antwortet, merkt nicht, dass sie die falschen Aufgaben zeigt.

</details>

<details>
<summary>Welche Fälle vergisst man beim Testen am häufigsten?</summary>

Die Ränder (leere Liste, genau 100 Zeichen) und die Fehler (leerer Titel, unbekannte Nummer). Der Normalfall wurde beim Entwickeln schon ausprobiert.

</details>

- Der Skill gibt jedem Test denselben Weg: Lücke finden, Fälle ableiten, schreiben, ausführen.
- Coverage zeigt, was **nicht** getestet ist. Sie zeigt nicht, ob die Tests gut sind.

## Begriffe

| Begriff | Bedeutung |
| --- | --- |
| Normalfall | gültige Eingabe, erwartetes Ergebnis |
| Grenzfall | genau am Rand einer Regel, z. B. 100 Zeichen oder leere Liste |
| Fehlerfall | ungültige Eingabe oder unbekannte Nummer |
| Unit-Test | prüft eine Funktion allein, z. B. `next_id()` |
| Integrationstest | prüft mehrere Teile zusammen, z. B. Route, Service und Datei |
| Coverage | Anteil der Codezeilen, die beim Testen ausgeführt werden |

Die Tests der FocusList sind Integrationstests: `client.post("/tasks", …)` läuft durch Route, Service und Speicher.

## Coverage lesen

```bash
python -m pytest --cov=focuslist --cov-report=term-missing
```

![Terminal mit zwei Messungen: vorher 82 Prozent mit 5 Tests, nachher 98 Prozent mit 14 Tests; die Spalte Missing nennt die ungetesteten Zeilen](../assets/images/m05/coverage.png)
_Quelle: eigener Screenshot, FocusList v1, 13.12.2026._

- `Stmts`: Anweisungen, `Miss`: nie ausgeführt, `Missing`: deren Zeilennummern.
- `routes.py 30-33` heißt: Das Erledigen einer Aufgabe hat kein Test je aufgerufen.

Warum 100 % nichts beweist: Dieser Test führt alle Zeilen der Route aus und prüft nichts.

```python
def test_erledigen(client):
    client.post("/tasks/1/complete")
```

## Drei Tests nach Vorlage

`test-template.py` zeigt je ein Beispiel im Aufbau vorbereiten, ausführen, prüfen:

```python
# Normalfall
def test_anlegen_speichert_aufgabe(client, app):
    data = {"title": "Bericht schreiben", "priority": "high"}

    response = client.post("/tasks", data=data)

    assert response.status_code == 302
    titles = [t["title"] for t in load_tasks(app.config["DATA_PATH"])]
    assert "Bericht schreiben" in titles


# Grenzfall: Liste ohne Treffer
def test_filter_ohne_treffer_zeigt_hinweis(client):
    client.post("/tasks/3/delete")

    response = client.get("/?status=done")

    assert "Keine Aufgaben vorhanden." in response.get_data(as_text=True)


# Fehlerfall: unbekannte Nummer
def test_unbekannte_id_liefert_404(client):
    response = client.post("/tasks/999/complete")

    assert response.status_code == 404
```

Status 302 bedeutet: Der Server leitet nach dem Formular auf die Liste um.

## Der Skill `test-writer`

Kern der fertigen `SKILL.md`:

```markdown
---
name: test-writer
description: Schreibt pytest-Tests für FocusList (Routen, API, Regeln in focuslist/tasks.py)
  mit Normalfall, Grenzfall und Fehlerfall und führt sie aus. Verwenden, wenn Tests geschrieben,
  ergänzt oder repariert werden sollen oder Coverage-Lücken zu schließen sind.
---

1. Lücken finden: `python -m pytest --cov=focuslist --cov-report=term-missing`
2. Code lesen: Route und aufgerufene Funktion
3. Fälle ableiten: Normalfall, Grenzfall, Fehlerfall
4. Tests schreiben nach [test-template.py](./test-template.py)
5. Ausführen. Bei Rot: Test falsch → Test korrigieren. Code falsch → melden, Test bleibt rot.

Nie einen Test löschen, überspringen oder abschwächen, nur damit er grün wird.
```

Schritt 5 ist der wichtigste. Ohne ihn passt ein Agent gern die Erwartung an den falschen Code an.

## Typische Fehler

| Symptom | Ursache | Lösung |
| --- | --- | --- |
| `/test-writer` erscheint nicht | Ordnername und `name` verschieden | angleichen, neue Sitzung öffnen |
| Skill greift nie von selbst | `description` ohne „wann“ | „Verwenden, wenn …“ ergänzen |
| `unrecognized arguments: --cov` | venv nicht aktiv | venv aktivieren, `python -m pytest` nutzen |
| Tests grün, prüfen aber nichts | nur Statuscode geprüft | Text, JSON oder gespeicherte Daten prüfen |

## Übung

**Dauer:** ca. 20 Minuten · **Start:** FocusList v1 · **Referenz:** `project/focuslist/steps/m05/.github/skills/test-writer/`

1. Kopiere die Vorlagen, Ausführung im Ordner der Kursunterlagen:

   ```bash
   python3 project/focuslist/catch_up.py vorlagen m05 $HOME/kurs/focuslist
   ```

2. Öffne `.github/skills/test-writer/SKILL.md` und fülle die drei Lücken: `description`, die zwei fehlenden Fälle, das Vorgehen bei Rot.
3. Miss die Coverage mit dem Befehl von oben und notiere den Wert unter `TOTAL`.
4. Öffne eine neue Sitzung, wähle **Agent** und sende: `/test-writer Schließe die Lücken in routes.py, tasks.py und store.py. GET /api/tasks auslassen.`
5. Lies die neuen Tests, nimm sie mit **Keep** an und miss erneut.

**Checkpoint:** Alle Tests sind grün, die Coverage liegt über 95 %, geändert sind nur Dateien unter `tests/`.

<details>
<summary>Lösungsweg</summary>

| Lücke | Lösung |
| --- | --- |
| 1 | `description` wie oben |
| 2 | Grenzfall: leere Liste, genau 100 Zeichen. Fehlerfall: ungültige Eingabe, unbekannte ID |
| 3 | Test falsch: Test korrigieren. Code falsch: Test rot lassen und melden |

Die Referenz kommt von 5 Tests und 82 % auf 14 Tests und 98 %. Offen bleiben zwei Zeilen: `GET /api/tasks`, das im REST-Lab dieses Moduls neu entsteht.

Meldet der Agent einen Fehler im Code, hat der Skill funktioniert: v1 speichert z. B. noch leere Titel. Den Test dazu für diese Übung verwerfen.

</details>

## Fazit

- Normalfall, Grenzfall, Fehlerfall: drei Fragen pro Funktion.
- Coverage findet Lücken, Prüfungen finden Fehler.
- Ein roter Test wird erklärt, nie passend gemacht.
