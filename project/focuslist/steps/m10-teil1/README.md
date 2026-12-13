# FocusList

Web-App für Aufgaben: Flask 3, Jinja2-Templates, Tailwind CSS v4, Daten in `data/tasks.json`.

## Start

Einmalig im Projektordner:

```bash
python3 -m venv .venv                          # Windows: python -m venv .venv
source .venv/bin/activate                      # Windows: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
cp .env.example .env                           # danach FOCUSLIST_SECRET eintragen
npm install
npm run build:css
```

Ersten Admin anlegen (fragt nach dem Passwort, mindestens 10 Zeichen):

```bash
flask --app focuslist create-user anna --role admin
```

Danach jedes Mal:

```bash
flask --app focuslist run --debug
```

Adresse: <http://127.0.0.1:5000>. Port belegt (macOS: AirPlay)? `--port 5001` anhängen.

## Test

```bash
python -m pytest
```

## Quality Gate

```bash
python tools/gate.py        # Tests, Coverage ab 90 %, Sicherheits-Scan
python -m pytest e2e        # Browser-Test, einmalig vorher: python -m playwright install chromium
```

## Staging

```bash
python tools/deploy.py staging
```

Kopiert die App nach `$HOME/kurs/staging` und startet sie auf <http://127.0.0.1:5050>. Jeder Deploy steht in `deployments.csv`. Vorhandene Daten auf Staging bleiben erhalten und werden vorher nach `backups/` gesichert.

## Pipeline und DORA-Metriken

`.github/workflows/ci.yml` führt das Quality Gate, die Paketprüfung und den Browser-Test auf GitHub aus.

```bash
python tools/dora.py                          # eigene Deployments aus deployments.csv
python tools/dora.py deployments-sample.csv   # Beispieldaten: je 15 Deployments ohne und mit Gate
```

## CSS

`npm run build:css` baut `static/app.css` einmal, `npm run css` baut bei jeder Änderung neu (eigenes Terminal).

## Ordner

| Pfad | Inhalt |
| --- | --- |
| `focuslist/` | App: Routen, Speichern, Templates |
| `data/tasks.json` | Aufgaben |
| `static/src/input.css` | Tailwind-Eingabe |
| `tests/` | Tests |
