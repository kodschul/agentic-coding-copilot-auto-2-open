---
name: test-writer
description: LÜCKE 1 - Was macht der Skill, und wann soll der Agent ihn laden?
argument-hint: "[Route, Datei oder Funktion, z. B. /api/tasks]"
---

# Skill: test-writer

Schreibt Tests, die Verhalten prüfen. Schreibt nur unter `tests/`, nie im Produktcode.

## Schritte

1. **Lücken finden.** `python -m pytest --cov=focuslist --cov-report=term-missing` ausführen. Die Spalte `Missing` nennt die ungetesteten Zeilen.
2. **Code lesen.** Die betroffene Route und die aufgerufene Funktion in `focuslist/tasks.py` öffnen: Eingaben, Ausgaben, gespeicherte Daten.
3. **Fälle ableiten** und als kurze Liste ausgeben:
   - Normalfall: gültige Eingabe, erwartetes Ergebnis
   - LÜCKE 2: Grenzfall mit Beispiel
   - LÜCKE 2: Fehlerfall mit Beispiel
4. **Tests schreiben** nach [test-template.py](./test-template.py), eine Datei pro Thema: `tests/test_<thema>.py`. Die Fixtures `client` und `app` aus `tests/conftest.py` nutzen.
5. **Ausführen.** Bei Rot zuerst klären, was falsch ist:
   - LÜCKE 3: Was tun, wenn der Test falsch ist?
   - LÜCKE 3: Was tun, wenn der Code falsch ist?

Nie einen Test löschen, überspringen oder abschwächen, nur damit er grün wird.

## Fertig, wenn

- jede betroffene Route Normal-, Grenz- und Fehlerfall hat,
- jeder Test mehr prüft als den Statuscode (Text, JSON oder gespeicherte Daten),
- alle Tests grün sind.

## Bericht

```text
Neue Tests: <Anzahl> in <Dateien>
Coverage: <vorher> → <nachher>
Gefundene Fehler im Code: <keine | Datei:Zeile und Beschreibung>
```
