# Lab 6.2: Skill `security-checker`

**Leitfragen:**

<details>
<summary>Was kann passieren, wenn jemand Programmcode als Aufgabentitel eintragen kann?</summary>

Der Browser jeder Person, die die Seite öffnet, führt ihn aus. Er kann Inhalte verändern, Eingaben mitlesen oder im Namen dieser Person klicken.

</details>

<details>
<summary>Warum soll ein Prüfer lieber berichten als selbst ändern?</summary>

Wer nebenbei repariert, vermischt Fund und Änderung. Niemand sieht mehr, was gefunden wurde und ob die Korrektur stimmt.

</details>

- Der Skill arbeitet eine feste Checkliste ab und liefert einen Bericht.
- Er ändert nichts. Behoben wird danach, jeder Fix bekommt einen Test.
- Eine kleine Probe zeigt vorher rot und nachher grün.

## Begriffe

| Begriff | Bedeutung |
| --- | --- |
| Secret | geheimer Wert wie Passwort oder Schlüssel |
| Umgebungsvariable | Wert, den das Betriebssystem einem Programm mitgibt, außerhalb des Codes |
| `.env` | Datei mit solchen Werten, nur auf dem eigenen Rechner |
| Befund | Fund mit Beleg: Datei und Zeile |
| Schwere | hoch: direkt ausnutzbar · mittel: unter Bedingungen · niedrig: Vorsorge |

## Was die Scanner aus Lab 6.1 nicht melden

| Problem | Warum übersehen |
| --- | --- |
| `\|safe` in `index.html` | `bandit` liest nur Python, keine HTML-Vorlagen |
| Formular nimmt leere Titel an | das Werkzeug kennt die Regel „1 bis 100 Zeichen“ nicht |
| Debug-Modus in `run.py` | `bandit` sucht ihn nur in Dateien, die Flask direkt importieren |

Solche Fragen brauchen Verständnis für das Projekt. Das liefert ein Agent mit Checkliste.

![Stored XSS in vier Schritten: Ein Angreifer speichert einen Kommentar mit Skript, das Opfer ruft die Seite auf, der Server liefert das Skript mit aus, das Skript schickt das Cookie des Opfers an den Angreifer](https://thumb.wikimedia.org/wikipedia/commons/thumb/c/cd/Cross-Site_Scripting_%28XSS%29.png/500px-Cross-Site_Scripting_%28XSS%29.png)
_Quelle: Wikimedia Commons, „Cross-Site Scripting (XSS).png“ (https://commons.wikimedia.org/wiki/File:Cross-Site_Scripting_(XSS).png), Batka savemazaalai, CC BY-SA 4.0, abgerufen am 07.11.2026._

## Checkliste aus den OWASP Top 10

`checklist.md` liegt neben der `SKILL.md`. Die wichtigsten Punkte:

| Punkt | OWASP | Prüffrage |
| --- | --- | --- |
| Ausgabe im HTML | A05 | Steht irgendwo `\|safe` bei Nutzerdaten? |
| Eingaben | A05, A06 | Nutzt jede Route, die speichert, `tasks.validate()`? |
| Secrets und Konfiguration | A02, A04 | Steht ein Schlüssel oder `debug=True` im Code? |
| Zugriffsrechte | A01 | Liefert eine unbekannte Nummer 404? |
| Pakete | A03 | Ist `pip-audit` ohne Fund? |

Kern der `SKILL.md`:

```markdown
Findet Sicherheitsprobleme und berichtet sie. **Ändert keine Datei.**

2. **Checkliste abarbeiten.** Jeden Punkt aus [checklist.md](./checklist.md) im Code nachsehen,
   nicht aus dem Gedächtnis urteilen.
3. **Befunde belegen.** Datei und Zeile nennen, dazu in einem Satz, wie ein Angriff aussieht.
```

## Sichere Korrekturen in FocusList v3

| Befund in v2 | Korrektur in v3 |
| --- | --- |
| Hinweis mit `\|safe` aus der Adresszeile | `flash("Aufgabe … angelegt.")`, Jinja2 wandelt Sonderzeichen um |
| `secret_key = "dev"` | Wert aus der Umgebung |
| `run.py` mit `debug=True` | Datei gelöscht, `--debug` nur noch beim Starten |
| Formular ohne Prüfung | dieselbe Funktion `validate()` wie in der API |

Der Schlüssel kommt jetzt von außen:

```python
app.secret_key = os.environ.get("FOCUSLIST_SECRET") or secrets.token_hex(32)
```

Fehlt der Wert, erzeugt die App bei jedem Start einen zufälligen. Die Vorlage `.env.example` zeigt, welche Werte nötig sind, und enthält selbst keine echten.

## Probe gegen die laufende App

`tools/dast_probe.py` ist ein kleiner DAST: Das Skript schickt vier schlechte Eingaben an die App und prüft die Antworten.

![Terminal: Probe vorher mit drei Zeilen FEHLER und einer Zeile OK, nachher viermal OK](../assets/images/m06/dast.png)
_Quelle: eigener Screenshot, FocusList v2 und v3, 13.12.2026._

Nach der Korrektur erscheint das Skript als Text:

![FocusList v3: Der Titel „<script>alert(1)</script>“ steht als normaler Text im Hinweis und in der Liste](../assets/images/m06/script-as-text.png)
_Quelle: eigener Screenshot, FocusList v3, 13.12.2026._

## Typische Fehler

| Symptom | Ursache | Lösung |
| --- | --- | --- |
| Skill repariert nebenbei | Verbot fehlt oder steht am Ende | „Ändert keine Datei“ fett nach oben |
| Befunde ohne Zeile | kein Beleg verlangt | „Datei und Zeile nennen“ ergänzen |
| Bericht zeigt den Schlüssel | keine Regel dazu | „Werte von Secrets nie ausgeben“ |
| Probe bleibt beim Script-Titel rot | nur die Liste geprüft, nicht der Hinweis | `?created=` und `\|safe` entfernen, `flash()` nutzen |

## Übung

**Dauer:** ca. 25 Minuten · **Start:** FocusList v2 mit den Vorlagen aus Lab 6.1 · **Referenz:** `project/focuslist/steps/m06/`

1. Fülle die Lücken in `.github/skills/security-checker/SKILL.md` (`description`, Bedeutung der Schwere) und `checklist.md` (drei Punkte).
2. Öffne eine neue Sitzung, wähle **Agent** und sende `/security-checker`. Speichere die Antwort als `docs/security-report.md`.
3. Starte die App und führe die Probe im zweiten Terminal aus:

   ```bash
   python tools/dast_probe.py
   ```

4. Sende: „Behebe alle Befunde mit Schwere hoch und mittel aus `docs/security-report.md`. `python-dotenv` ist schon in `requirements.txt`. Schreibe danach mit /test-writer je Befund einen Test.“
5. Lies den Diff, starte die App neu, wiederhole die Probe und `python -m bandit -q -r focuslist`.

**Checkpoint:** Der Bericht nennt zu jedem Befund OWASP-Nummer, Datei und Zeile. Die Probe ist erst rot, dann viermal `OK`. `bandit` meldet nichts mehr, alle Tests sind grün.

![FocusList v3: Nach dem Absenden eines leeren Titels steht die rote Meldung „Der Titel darf nicht leer sein.“ über dem Formular; der Script-Titel erscheint in der Liste als Text](../assets/images/m06/validation-error.png)
_Quelle: eigener Screenshot, FocusList v3, 13.12.2026._

<details>
<summary>Lösungsweg</summary>

| Lücke | Lösung |
| --- | --- |
| `description` | „Prüft FocusList auf Sicherheitslücken anhand einer Checkliste und liefert einen Bericht mit OWASP-Nummern. Ändert keinen Code. Verwenden für Sicherheits-Reviews und vor jeder Auslieferung.“ |
| Schwere | hoch: direkt ausnutzbar · mittel: unter Bedingungen ausnutzbar oder falsche Daten möglich · niedrig: Vorsorge |
| Checkliste | kein `\|safe` · jede speichernde Route nutzt `tasks.validate()` · Schlüssel nur in der Umgebung |

Auszug aus dem Referenzbericht:

| Befund | OWASP | Datei | Schwere |
| --- | --- | --- | --- |
| Text aus `?created=` kommt mit `\|safe` ungeprüft ins HTML | A05 | `index.html:15` | hoch |
| Schlüssel im Code, Cookies lassen sich fälschen | A04 | `__init__.py:13` | hoch |
| `debug=True` im Code | A02 | `run.py:6` | hoch |
| Formular prüft Titel und Priorität nicht | A06 | `routes.py:22` | mittel |
| keine Anmeldung | A01 | `routes.py` | niedrig, solange nur lokal |

Test für den ersten Befund:

```python
def test_script_im_titel_erscheint_als_text(client):
    html = client.post("/tasks", data={"title": SCRIPT, "priority": "low"},
                       follow_redirects=True).get_data(as_text=True)

    assert SCRIPT not in html
```

`follow_redirects=True` ist wichtig: Der Hinweis erscheint erst auf der Seite nach der Umleitung.

</details>

## Fazit

- Scanner finden Muster, der Skill prüft gegen die Regeln des Projekts.
- Erst berichten, dann beheben, dann mit Test und Probe belegen.
- Status-quo-Liste: Zeile 1, 2 und 3 sind behoben.
