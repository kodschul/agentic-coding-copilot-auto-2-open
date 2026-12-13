# Lab 6.3: Performance-Audit der Aufgabenliste

**Leitfragen:**

<details>
<summary>Woran merkt man, dass eine Seite langsam ist, bevor sich jemand beschwert?</summary>

Durch regelmäßiges Messen mit realistisch vielen Daten. Mit drei Beispielaufgaben ist jede Seite schnell.

</details>

<details>
<summary>Warum ist eine Vermutung über die Ursache gefährlich?</summary>

Man optimiert die falsche Stelle, macht den Code komplizierter und die Seite bleibt langsam. Erst eine Messung zeigt, wo die Zeit bleibt.

</details>

- Reihenfolge: messen, Ursache belegen, ändern, wieder messen.
- Ergebnis ist FocusList v3: geprüft, sicher und schnell bei 20.000 Aufgaben.

## Begriffe

| Begriff | Bedeutung |
| --- | --- |
| Antwortzeit | Zeit zwischen Anfrage und vollständiger Antwort |
| Median | mittlerer Wert einer Messreihe; ein Ausreißer verfälscht ihn nicht |
| Engpass | die Stelle, die am meisten Zeit kostet |
| Pagination | große Listen auf mehrere Seiten verteilen |
| Profiler | Werkzeug, das zeigt, welche Funktion wie lange braucht |

## Typische Bremsen in Web-Apps

| Bremse | Beispiel | Abhilfe |
| --- | --- | --- |
| zu viele Daten pro Seite | 20.000 Aufgaben auf einmal | Pagination |
| Arbeit in einer Schleife | Datei pro Aufgabe neu lesen | einmal vor der Schleife lesen |
| wiederholte Berechnung | gleiche Summe bei jedem Aufruf | Ergebnis merken (Cache) |

## Messung mit 20.000 Aufgaben

```bash
python tools/seed_tasks.py
flask --app "focuslist:create_app('data/viele.json')" run --port 5001
python tools/measure.py http://127.0.0.1:5001/
```

- `seed_tasks.py` schreibt die Testdaten in `data/viele.json`. Die eigenen Aufgaben bleiben unberührt.
- Der zweite Befehl startet eine zweite App mit diesen Daten auf Port 5001.
- `measure.py` ruft die Seite fünfmal auf und nennt den Median.

| Messung | Antwortzeit | Größe der Seite |
| --- | --- | --- |
| vorher, alle Aufgaben auf einer Seite | 450 ms | 14.879 KB |
| nachher, 50 Aufgaben pro Seite | 39 ms | 39 KB |

Gemessen auf einem Laptop am 13.12.2026. Eigene Werte weichen ab, das Verhältnis bleibt.

## Prompt für den Performance-Audit

```text
Die Startseite braucht mit 20.000 Aufgaben 450 ms und ist 14.879 KB groß.
Finde die Ursache und belege sie mit einer eigenen Messung, z. B. mit cProfile.
Ändere noch nichts. Nenne den Engpass, den Anteil an der Gesamtzeit und
die kleinste Änderung, die hilft.
```

`cProfile` ist der Profiler, den Python mitbringt. „Ändere noch nichts“ trennt die Diagnose von der Reparatur.

Ergebnis: Die meiste Zeit kostet das Template. Es erzeugt 20.000 Einträge mit je zwei Formularen. Einmal die Datei lesen dauert dagegen nur rund 16 ms.

## Pagination in v3

```python
PAGE_SIZE = 50


def paginate(tasks, page):
    pages = max(1, -(-len(tasks) // PAGE_SIZE))
    page = min(max(page, 1), pages)
    start = (page - 1) * PAGE_SIZE
    return tasks[start:start + PAGE_SIZE], page, pages
```

- `-(-a // b)` teilt und rundet auf: 101 Aufgaben ergeben 3 Seiten.
- Die zweite Zeile fängt unsinnige Seitenzahlen wie `-5` oder `9999` ab.

![FocusList v3 mit 20.000 Aufgaben: Unter der Liste steht „Seite 1 von 400“ mit dem Link „Weiter“](../assets/images/m06/paging.png)
_Quelle: eigener Screenshot, FocusList v3, 13.12.2026._

## Typische Fehler

| Symptom | Ursache | Lösung |
| --- | --- | --- |
| Messung immer schnell | App läuft mit drei Aufgaben | App mit `data/viele.json` starten |
| Agent ändert sofort Code | Diagnose nicht abgegrenzt | „Ändere noch nichts“ |
| Zähler zeigt nur 50 | gezählt wird die Seite statt der Liste | Anzahl vor dem Aufteilen bestimmen |
| Filter geht auf Seite 2 verloren | Link enthält den Filter nicht | `status` im Link mitgeben |

## Übung

**Dauer:** ca. 15 Minuten · **Start:** FocusList nach Lab 6.2 · **Referenz:** `project/focuslist/steps/m06/docs/performance.md`

1. Erzeuge die Testdaten, starte die zweite App und miss die Startseite mit den drei Befehlen von oben.
2. Sende den Prompt für den Audit mit den eigenen Werten in **Agent**.
3. Sende: „Ergänze eine seitenweise Anzeige mit 50 Aufgaben pro Seite als `paginate()` in `tasks.py`. Links ‚Zurück‘ und ‚Weiter‘, der Filter bleibt erhalten. Schreibe Tests.“
4. Starte die zweite App neu und miss erneut.
5. Lass beide Messungen, Ursache und Änderung in `docs/performance.md` festhalten.

**Checkpoint:** Die Seite ist deutlich kleiner als 100 KB, die Antwortzeit fällt auf einen Bruchteil, alle Tests sind grün. Das ist FocusList v3.

<details>
<summary>Lösungsweg</summary>

Erwartete Ausgabe nach der Änderung:

```text
http://127.0.0.1:5001/
Antwortzeit: 39 ms (Median aus 5 Aufrufen)
Größe:       39 KB
```

Grenze der Lösung: Die App liest die JSON-Datei weiterhin bei jedem Aufruf ganz. Bei sehr großen Mengen ist eine Datenbank der nächste Schritt. Dank der Schichten ändert sich dafür nur `store.py`.

</details>

## Fazit

- Messen, Ursache belegen, ändern, wieder messen.
- Eine Zahl vorher und nachher schlägt jede Vermutung.
- Die kleinste Änderung, die hilft, ist meist die beste.
