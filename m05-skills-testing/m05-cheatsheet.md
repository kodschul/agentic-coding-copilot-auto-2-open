# Cheatsheet Modul 5: Skills, Tests und REST

Stand: 12/2026

## Skill anlegen

| Schritt | Regel |
| --- | --- |
| Ordner | `.github/skills/<name>/` |
| Datei | genau `SKILL.md` |
| `name` | gleich dem Ordnernamen |
| `description` | was der Skill tut, „Verwenden, wenn …“ |
| Inhalt | nummerierte Schritte, „fertig, wenn“, Berichtsform |
| Aufruf | `/<name>` oder automatisch über die `description` |

## Testbefehle

| Befehl | Wirkung |
| --- | --- |
| `python -m pytest` | alle Tests |
| `python -m pytest tests/test_api.py` | eine Datei |
| `python -m pytest --cov=focuslist --cov-report=term-missing` | Coverage mit ungetesteten Zeilen |
| `java -jar lib/junit.jar execute --class-path out --scan-class-path` | JUnit im Ordner `cross-language` |
| `pwsh -Command "Invoke-Pester scripts -Output Detailed"` | Pester |

## Drei Fälle pro Funktion

| Fall | Beispiel |
| --- | --- |
| Normalfall | gültige Aufgabe anlegen |
| Grenzfall | 100 Zeichen, leere Liste |
| Fehlerfall | 101 Zeichen, unbekannte Nummer |

## Testwerkzeuge

| | `pytest` | JUnit | Pester |
| --- | --- | --- | --- |
| Test | `def test_…():` | `@Test void …()` | `It "…" { }` |
| Prüfung | `assert a == b` | `assertEquals(b, a)` | `$a \| Should -Be $b` |
| Fehler erwartet | `pytest.raises(…)` | `assertThrows(…)` | `{ … } \| Should -Throw` |

## Code in eine andere Sprache übertragen

1. Regelfälle als Tabelle festhalten.
2. „Verhalten gleich, nicht Zeile für Zeile“ in den Prompt.
3. Fälle als Tests in der Zielsprache ausführen.
4. `null`, Leerzeichen und Zeichenlänge einzeln prüfen.

## REST

| Methode | Wirkung | Erfolg |
| --- | --- | --- |
| `GET` | lesen | 200 |
| `POST` | anlegen | 201 |
| `PUT` | ersetzen | 200 |
| `DELETE` | löschen | 204 |

400: Anfrage falsch · 404: nicht gefunden
