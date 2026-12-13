# Lab 8.2: Agent mit Browser und E2E-Test

**Leitfragen:**

<details>
<summary>Was kann der Agent bisher nicht sehen, was man selbst im Browser sieht?</summary>

Die fertige Seite: Abstände, abgeschnittene Buttons, ob ein Klick etwas auslöst. Bisher kennt er nur Code und Text aus dem Terminal.

</details>

<details>
<summary>Wie testet man heute, ob ein Formular auf dem Handy funktioniert?</summary>

Meist von Hand, mit dem eigenen Handy oder einem schmalen Browserfenster. Bei kleinen Änderungen lässt man es oft weg.

</details>

- MCP gibt einem Agenten zusätzliche Werkzeuge, hier einen Browser.
- Der Agent findet damit Layoutfehler und behebt sie.
- Ein E2E-Test hält das Ergebnis dauerhaft fest.

## Begriffe

| Begriff | Bedeutung |
| --- | --- |
| MCP (Model Context Protocol) | gemeinsamer Anschluss zwischen Agenten und Werkzeugen, vergleichbar mit USB |
| MCP-Server | Programm, das Werkzeuge anbietet, z. B. „Seite öffnen“ |
| Playwright | Werkzeug von Microsoft, das einen Browser steuert |
| E2E-Test (End-to-End) | prüft einen ganzen Ablauf aus Sicht der Nutzer |
| responsiv | Layout passt sich der Bildschirmbreite an |

## MCP als Anschluss für Werkzeuge

![Diagramm: KI-Anwendungen links, MCP als gemeinsames Protokoll in der Mitte, Datenquellen und Werkzeuge rechts](https://mintcdn.com/mcp/bEUxYpZqie0DsluH/images/mcp-simple-diagram.png)
_Quelle: Model Context Protocol Docs, Introduction (https://modelcontextprotocol.io/docs/getting-started/intro), Model Context Protocol, CC BY 4.0, abgerufen am 07.11.2026._

Anthropic hat MCP im November 2024 veröffentlicht. Seit Dezember 2025 liegt es bei einer Stiftung unter dem Dach der Linux Foundation ([Meldung vom 09.12.2025](https://www.linuxfoundation.org/press/linux-foundation-announces-the-formation-of-the-agentic-ai-foundation)).

Der Server steht in `.mcp.json` im Projektordner. Quelle: [MCP configuration reference](https://code.visualstudio.com/docs/agents/reference/mcp-configuration), Stand: 13.12.2026

```json
{
  "mcpServers": {
    "playwright": {
      "command": "npx",
      "args": ["-y", "@playwright/mcp@latest"]
    }
  }
}
```

`npx` lädt das Paket und startet es. `playwright` ist der Name, unter dem die Werkzeuge im Chat erscheinen.

| Risiko | Regel |
| --- | --- |
| ein Server führt Code auf dem eigenen Rechner aus | nur Server bekannter Hersteller einbinden |
| Zugangsdaten in `.mcp.json` | nie eintragen, die Datei wird geteilt |
| Webseite enthält Anweisungen an den Agenten | Freigaben lesen, nur eigene Seiten öffnen |

Die Organisation kann fremde MCP-Server sperren. Dann gilt der zweite Weg in der Übung.

## Browser als Prüfschritt des Agenten

![Diagramm: 1. Code ändern, 2. im Browser bedienen, 3. Ergebnis prüfen, 4. Ursache finden und beheben, danach von vorn](https://code.visualstudio.com/assets/docs/agents/browser-tools/browser-feedback-loop.png)
_Quelle: VS Code Docs, Browser tools (https://code.visualstudio.com/docs/agents/run/browser-tools), Microsoft, CC BY 3.0 US, abgerufen am 07.11.2026._

FocusList v4 auf einem Handy mit 375 Pixeln Breite: Die Buttons ragen über den Rand.

![FocusList v4 auf Handybreite: Die Buttons „Hinzufügen“, „Bearbeiten“ und „Löschen“ sind rechts abgeschnitten](../assets/images/m08/phone-before.png)
_Quelle: eigener Screenshot, FocusList v4, 13.12.2026._

![FocusList v5 auf Handybreite: Formularfelder und Button untereinander in voller Breite, die Buttons jeder Aufgabe in einer eigenen Zeile](../assets/images/m08/phone-after.png)
_Quelle: eigener Screenshot, FocusList v5, 13.12.2026._

| Stelle | vorher | nachher |
| --- | --- | --- |
| Formular | `flex gap-2` | `flex flex-col gap-2 sm:flex-row` |
| Titelfeld | `w-96` | `w-full sm:flex-1` |

Klassen ohne Zusatz gelten für das Handy, Klassen mit `sm:` ab 640 Pixeln Breite.

## E2E-Test für das Anlegen einer Aufgabe

```python
def test_aufgabe_anlegen_und_erledigen(page, url):
    page.goto(url)
    page.get_by_label("Titel").fill("E2E-Aufgabe")
    page.get_by_label("Priorität").select_option("high")
    page.get_by_role("button", name="Hinzufügen").click()

    expect(page.get_by_text("Aufgabe „E2E-Aufgabe“ angelegt.")).to_be_visible()
```

Der Test bedient die Seite wie ein Mensch: Er sucht Felder nach ihrer Beschriftung, nicht nach ihrer Position. `url` startet die App mit einer Kopie der Beispieldaten.

| Testart | Läuft wo | Dauer | Wie viele |
| --- | --- | --- | --- |
| Unit, Integration | ohne Browser | Millisekunden | viele |
| E2E | echter Browser | Sekunden | wenige, die wichtigsten Abläufe |

Wegen der Dauer liegt der Test in einem eigenen Ordner `e2e/` und läuft nicht im Quality Gate nach jeder Runde.

## Typische Fehler

| Symptom | Ursache | Lösung |
| --- | --- | --- |
| Agent nutzt keinen Browser | Server nicht gestartet | Befehlspalette → **MCP: List Servers** → `playwright` → Start |
| Meldung über eine Richtlinie | Organisation sperrt MCP-Server | zweiter Weg in der Übung |
| `Executable doesn't exist` | Browser für `pytest` fehlt | `python -m playwright install chromium` |
| „Connection refused“ | App läuft nicht | App im eigenen Terminal starten |
| Layout unverändert | CSS nicht gebaut | `npm run build:css` |

## Übung

**Dauer:** ca. 17 Minuten · **Start:** FocusList nach Lab 8.1, App läuft · **Referenz:** `project/focuslist/steps/m08/`

1. Lege `.mcp.json` mit dem Inhalt von oben an und starte den Server. Bestätige die Frage, ob dem Server vertraut wird.
2. Öffne eine neue Sitzung in **Agent** und sende:

   ```text
   Öffne http://127.0.0.1:5000 mit dem Playwright-Browser in 375 × 812 Pixeln.
   Lege die Aufgabe „Handy-Test“ mit Priorität hoch an und mache einen Screenshot.
   Beschreibe alle Darstellungsfehler. Ändere noch keinen Code.
   ```

3. Sende danach:

   ```text
   Behebe die Fehler nur mit Tailwind-Klassen in den Templates: auf dem Handy
   untereinander in voller Breite, ab sm: nebeneinander. Baue das CSS und prüfe
   im Browser bei 375 und 1280 Pixeln.
   ```

4. Sende: „Speichere den Ablauf ‚Aufgabe anlegen und erledigen‘ als `e2e/test_create_task.py` mit pytest-playwright in Handybreite. Starte die App im Test mit einer Kopie von `tests/tasks.json`.“
5. Führe den Test aus:

   ```bash
   python -m playwright install chromium
   python -m pytest e2e
   ```

**Checkpoint:** Auf 375 Pixeln ist nichts abgeschnitten, der E2E-Test ist grün. Das ist FocusList v5.

Zweiter Weg ohne MCP-Server: Öffne die App im Browser, stelle die Entwicklerwerkzeuge auf Handybreite, ziehe einen Screenshot in den Chat und fahre mit Schritt 3 fort.

<details>
<summary>Lösungsweg</summary>

Typischer Befund: „Das Formular steht in einer Zeile und ragt über den Rand. Die Buttons der Einträge werden abgeschnitten.“

Erwartete Ausgabe der Referenz (ein Ablauf, dazu ein Test auf abgeschnittene Inhalte):

```text
2 passed in 2.05s
```

Der zweite Test vergleicht die Seitenbreite mit der Bildschirmbreite:

```python
assert page.evaluate("document.documentElement.scrollWidth") <= 375
```

Die Aufgabe „Handy-Test“ danach in der App löschen.

</details>

## Fazit

- MCP erweitert den Agenten um Werkzeuge, hier um Augen und Hände im Browser.
- Einmal vom Agenten gefunden, dauerhaft als E2E-Test gesichert.
- Status-quo-Liste: Zeile 7 ist behoben.
