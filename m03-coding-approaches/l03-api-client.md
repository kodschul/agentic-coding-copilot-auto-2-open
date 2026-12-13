# Lab 3.3: API-Client aus einer echten Antwort erzeugen

**Leitfragen:**

<details>
<summary>Was muss man über eine fremde Schnittstelle wissen, bevor man sie anspricht?</summary>

Adresse, Methode, Felder der Antwort und was im Fehlerfall passiert. Alles, was fehlt, muss jemand raten, auch eine KI.

</details>

<details>
<summary>Warum ist ein echtes Beispiel oft besser als eine Beschreibung?</summary>

Ein Beispiel zeigt die genauen Feldnamen, Datentypen und Schreibweisen. Eine Beschreibung wie „liefert die Aufgaben“ lässt all das offen.

</details>

- Ein API-Client ist ein Programm, das die Schnittstelle eines anderen Programms aufruft.
- Der beste Kontext dafür ist eine echte Antwort, nicht ihre Beschreibung.

## Begriffe

| Begriff | Bedeutung |
| --- | --- |
| API | Schnittstelle, über die Programme miteinander sprechen |
| JSON | Textformat für Daten mit Namen und Werten |
| Client | Programm, das anfragt; der Server antwortet |
| Endpunkt | eine Adresse der API, z. B. `/api/tasks` |
| Timeout | Zeit, nach der ein Aufruf abbricht, statt ewig zu warten |
| Standardbibliothek | Module, die Python ohne Installation mitbringt |

## Echte JSON-Antwort als Kontext

Aufruf im Terminal, während die App läuft (Windows: `curl.exe`):

```bash
curl "http://127.0.0.1:5000/api/tasks?status=open"
```

Antwort, hier umgebrochen:

```json
[
  { "done": false, "id": 1, "priority": "high", "title": "Kursunterlagen lesen" },
  { "done": false, "id": 2, "priority": "medium", "title": "Tailwind ausprobieren" },
  { "done": false, "id": 4, "priority": "high", "title": "Bericht schreiben" }
]
```

| Ohne Beispiel rät die KI | Das Beispiel zeigt |
| --- | --- |
| Feldname `name` oder `title`? | `title` |
| `"priority": 1` oder `"high"`? | Text in Englisch |
| Liste direkt oder in `{"tasks": […]}`? | Liste direkt |

Dasselbe Muster funktioniert mit jeder fremden API: Antwort einmal holen, Kundendaten durch erfundene Werte ersetzen, als Kontext mitgeben.

## Prompt für den API-Client

```text
Ziel: Ein Terminal-Programm tools/client.py, das die offenen Aufgaben der laufenden FocusList anzeigt.

Kontext: GET http://127.0.0.1:5000/api/tasks?status=open antwortet so:
<hier die eigene Antwort aus dem Terminal einfügen>

Vorgaben:
- nur die Python-Standardbibliothek, keine neuen Pakete
- Adresse als optionales Argument, Standard http://127.0.0.1:5000
- Timeout 5 Sekunden; läuft die App nicht, eine verständliche Meldung statt einer langen Fehlerausgabe
- Priorität deutsch anzeigen: hoch, mittel, niedrig

Fertig, wenn: python tools/client.py die Anzahl und eine Zeile pro offener Aufgabe zeigt.
```

## Typische Fehler

| Symptom | Ursache | Lösung |
| --- | --- | --- |
| Meldung „nicht erreichbar“ | App läuft nicht oder auf anderem Port | App starten, Adresse als Argument angeben |
| `KeyError: 'name'` | Feldname geraten | echte Antwort in den Prompt einfügen |
| Agent will `requests` installieren | Vorgabe fehlt | ablehnen, „nur Standardbibliothek“ ergänzen |
| PowerShell zeigt bei `curl` eine Tabelle oder Warnung | `curl` ist dort ein anderer Befehl | `curl.exe` verwenden |

## Übung

**Dauer:** ca. 12 Minuten · **Start:** FocusList v0 aus Lab 3.2, App läuft · **Referenz:** `project/focuslist/steps/m03/tools/client.py`

1. Lege im Browser eine Aufgabe „Bericht schreiben“ mit Priorität hoch an.
2. Rufe die offenen Aufgaben mit `curl` im Terminal ab und kopiere die Antwort.
3. Öffne eine neue Sitzung, wähle **Agent** und sende den Prompt von oben mit der eigenen Antwort.
4. Nimm `tools/client.py` mit **Keep** an und führe `python tools/client.py` aus.
5. Stoppe die App mit Ctrl+C, führe den Client erneut aus und starte die App danach wieder.

**Checkpoint:** Das Terminal zeigt die offenen Aufgaben. Ohne laufende App erscheint eine kurze Meldung.

![Terminal: „python tools/client.py“ zeigt „3 offene Aufgaben“ und darunter drei Zeilen mit Nummer, Priorität und Titel](../assets/images/m03/client.png)
_Quelle: eigener Screenshot, FocusList v0, 13.12.2026._

<details>
<summary>Lösungsweg</summary>

Kern der Referenz:

```python
def fetch_open_tasks(base_url):
    with urlopen(f"{base_url}/api/tasks?status=open", timeout=5) as response:
        return json.load(response)


def main():
    base_url = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:5000"
    try:
        tasks = fetch_open_tasks(base_url)
    except OSError as error:
        sys.exit(f"FocusList nicht erreichbar unter {base_url}: {error}")
```

`urlopen` gehört zur Standardbibliothek. Alle Verbindungsfehler sind dort ein `OSError`, deshalb genügt eine Stelle für die Meldung.

</details>

## Fazit

- Eine echte Antwort als Kontext erspart der KI das Raten.
- Kundendaten vorher durch erfundene Werte ersetzen.
- Grenzen wie „nur Standardbibliothek“ und „Timeout“ gehören in den Prompt.
