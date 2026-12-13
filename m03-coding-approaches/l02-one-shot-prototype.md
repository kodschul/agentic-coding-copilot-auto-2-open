# Lab 3.2: CRUD-Prototyp mit einem Prompt

**Leitfragen:**

<details>
<summary>Wie viel kann ein einziger Auftrag leisten?</summary>

Viel: Ein Prompt mit sechs Funktionen liefert in wenigen Minuten eine Seite mit Formular, Filter und Schnittstelle.

</details>

<details>
<summary>Was entscheidet jemand selbst, wenn der Auftrag es offen lässt?</summary>

Alles Übrige: Aufbau, Fehlerfälle, Tests, Sicherheit. Ein Handwerker ohne genaue Angaben wählt ebenfalls selbst, und das Ergebnis passt oder passt nicht.

</details>

- Ein guter Prompt hat vier Teile: Ziel, Kontext, Vorgaben, „fertig, wenn“.
- Was der Prompt offen lässt, entscheidet der Agent still.
- Ergebnis dieses Labs ist FocusList v0: schnell gebaut, ungeprüft.

## Begriffe

| Begriff | Bedeutung |
| --- | --- |
| Prompt-Engineering | Aufträge an eine KI so formulieren, dass das Ergebnis vorhersehbar wird |
| One-Shot-Prompt | ein einziger Prompt, der das ganze Ergebnis beschreibt |
| Boilerplate | Standardcode, der in jedem Projekt fast gleich aussieht, z. B. Formular und Route |
| CRUD | Create, Read, Update, Delete: anlegen, lesen, ändern, löschen. Die vier Grundfunktionen fast jeder Fachanwendung |
| Badge | kleines farbiges Etikett, hier für die Priorität |

CRUD und Boilerplate kann KI besonders gut, weil es davon sehr viele Beispiele gibt.

## Vier Teile eines guten Prompts

| Teil | Frage | Beispiel |
| --- | --- | --- |
| Ziel | Was soll entstehen? | „Neue Aufgaben lassen sich anlegen.“ |
| Kontext | Was muss man dazu wissen? | Dateien, Feldnamen, Beispieldaten |
| Vorgaben | Welche Grenzen gelten? | „keine neuen Pakete, sonst nichts ändern“ |
| Fertig, wenn | Woran erkennt man das Ergebnis? | „leerer Titel wird abgelehnt, Tests grün“ |

Ein sicherer Prompt enthält außerdem keine Passwörter, keine Schlüssel und keine Kundendaten. Erfundene Beispiele reichen aus.

## Vager und präziser Prompt im Vergleich

Gleiches Projekt, gleiches Modell, zwei Prompts. Beispiellauf vom 13.12.2026 mit dem Modell Claude Sonnet.

Vager Prompt:

```text
Mach aus der FocusList eine App, in der man Aufgaben anlegen kann.
```

Präziser Prompt:

```text
Ziel: In der FocusList lassen sich neue Aufgaben anlegen.
Kontext: focuslist/__init__.py (Route), focuslist/store.py (Speichern),
focuslist/templates/index.html (Liste). Eine Aufgabe hat id, title,
priority (low, medium, high) und done.
Vorgaben: Formular mit Titel und Priorität über der Liste, Route POST /tasks,
danach zurück zur Liste. Titel 1 bis 100 Zeichen, sonst Status 400 mit Meldung.
Neue id = größte id + 1. Keine neuen Pakete, sonst nichts ändern.
Fertig, wenn: Die neue Aufgabe erscheint in der Liste, ein leerer Titel wird
abgelehnt, und pytest ist grün, mit je einem Test für beide Fälle.
```

| Fall | Ergebnis vager Prompt | Ergebnis präziser Prompt |
| --- | --- | --- |
| normale Aufgabe | angelegt | angelegt |
| leerer Titel | verschwindet ohne Meldung | 400: „Der Titel muss 1 bis 100 Zeichen lang sein.“ |
| 101 Zeichen | wird gespeichert | 400 mit derselben Meldung |
| unbekannte Priorität | wird still zu „mittel“ | 400 mit Meldung |
| Tests | 2 neue, einer bestätigt das stille Ignorieren | 2 neue, beide prüfen die Vorgaben |

Beide Versionen laufen. Beim vagen Prompt hat der Agent drei Fachregeln selbst erfunden, und seine Tests bestätigen genau diese Erfindungen.

## Prompt für FocusList v0

Dieser Prompt beschreibt nur, was man sehen will. Aufbau, Fehlerfälle und Tests fehlen absichtlich:

```text
Mach aus FocusList eine richtige kleine Aufgaben-App. Bau bitte alles auf einmal ein:

1. Über der Liste ein Formular "Neue Aufgabe": Textfeld für den Titel, Auswahl für die Priorität (niedrig, mittel, hoch) und ein Button "Hinzufügen". Die neue Aufgabe wird gespeichert und erscheint sofort in der Liste.
2. Nach dem Anlegen oben ein grüner Hinweis: Aufgabe „<Titel>“ angelegt.
3. Die Priorität als farbiges Badge neben dem Titel: hoch rot, mittel gelb, niedrig grau.
4. Bei jeder offenen Aufgabe ein Button "Erledigt". Erledigte Aufgaben werden durchgestrichen angezeigt.
5. Über der Liste ein Filter mit den Links Alle, Offen und Erledigt.
6. Eine JSON-API unter /api/tasks, die alle Aufgaben als JSON liefert und mit ?status=open, ?status=done und ?status=all filtert.

Style alles mit Tailwind, modern und aufgeräumt.

Fertig ist es, wenn ich im Browser eine Aufgabe anlegen, als erledigt markieren und filtern kann und /api/tasks JSON liefert. Sag mir am Ende, wie ich die App starte.
```

JSON-API heißt: Die Adresse liefert Daten für andere Programme statt einer Webseite. Lab 3.3 nutzt sie.

## Typische Fehler

| Symptom | Ursache | Lösung |
| --- | --- | --- |
| Agent wartet endlos | er hat den Server selbst gestartet | Ausführung abbrechen, eigenen Server weiter nutzen |
| Badges ohne Farbe | neue Tailwind-Klassen fehlen im CSS | `npm run build:css`, Seite neu laden |
| Agent will ein Paket installieren | eigene Annahme | ablehnen |
| Seite zeigt einen Fehler | Ergebnis unvollständig | nicht reparieren, Referenzstand holen (siehe Übung) |

## Übung

**Dauer:** ca. 15 Minuten · **Start:** FocusList aus Lab 2.2, App läuft · **Referenz:** `project/focuslist/steps/m03/`

1. Öffne eine neue Sitzung, wähle **Agent** und sende den Prompt für v0 unverändert.
2. Lies jede Freigabe: Tests erlauben, Installationen und einen zweiten Serverstart ablehnen.
3. Nimm alle Änderungen mit **Keep** an, ohne den Code zu lesen. In diesem Lab ist das Absicht.
4. Baue das CSS mit `npm run build:css` und probiere im Browser alle sechs Funktionen aus.
5. Öffne <http://127.0.0.1:5000/api/tasks>.

**Checkpoint nach 15 Minuten:** Aufgaben lassen sich anlegen, erledigen und filtern. Läuft die eigene Version nicht, den Referenzstand v0 im Ordner der Kursunterlagen holen und den Abschnitt „Start“ in dessen `README.md` ausführen:

```bash
python3 project/focuslist/catch_up.py m04 $HOME/kurs/focuslist-v0
```

![FocusList v0 im Browser: Formular, Filter Alle, Offen und Erledigt sowie Aufgaben mit roten, gelben und grauen Badges](../assets/images/m03/v0-browser.png)
_Quelle: eigener Screenshot, FocusList v0, 13.12.2026._

<details>
<summary>Lösungsweg</summary>

Typischer Verlauf: Der Agent liest Route, Speicher und Template, ergänzt `POST /tasks`, `POST /tasks/<id>/complete` und `GET /api/tasks` und meldet „fertig“ mit einer Startanleitung.

Im Referenzstand sind geändert: `focuslist/__init__.py`, `focuslist/store.py`, beide Templates. Neu ist `run.py`, ein zweiter Startweg, den niemand bestellt hat. Neue Tests gibt es keine.

Das eigene Ergebnis sieht anders aus als die Referenz. Dasselbe Modell entscheidet bei jedem Lauf etwas anders.

</details>

## Fazit

- Ziel, Kontext, Vorgaben, „fertig, wenn“: Damit wird aus einem Wunsch ein Auftrag.
- Was offen bleibt, entscheidet der Agent, und seine Tests bestätigen es.
- v0 sieht fertig aus. Ob der Code gut ist, hat noch niemand geprüft.
