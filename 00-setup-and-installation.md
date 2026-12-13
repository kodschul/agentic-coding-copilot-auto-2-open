# Setup und Installation

Vor Tag 1 einrichten. Jeder Schritt endet mit einer Prüfung. Dauer: etwa 45 Minuten, die meiste Zeit laden Programme herunter.

## Benötigte Programme

Stand: 13.12.2026

| Programm | Version | Wofür | Ab Lab |
| --- | --- | --- | --- |
| VS Code | aktuelle Version | Editor, Copilot-Chat | 2.1 |
| GitHub Copilot | aktive Lizenz | Vorschläge, Chat, Agent | 2.1 |
| Python | 3.12 oder neuer | FocusList, Tests, Prüfungen | 2.1 |
| Node.js | 22.12 oder neuer | CSS bauen, Browser-Steuerung, OpenSpec | 2.1 |
| JDK | 17 oder neuer | Java-Tests | 5.3 |
| PowerShell mit Pester | 7 und 5 | Skript-Tests | 5.3 |
| OpenSpec | 1.3.1 | Specs | 10.2 |

Java, PowerShell und Pester kommen nur in Lab 5.3 vor. Fehlen sie, lassen sich die Dateien trotzdem erzeugen und mit der Referenz vergleichen.

## Terminal und Schreibweisen

Alle Befehle laufen im Terminal der IDE: bash oder zsh auf macOS und Linux, PowerShell auf Windows. Pfade mit `$HOME` funktionieren überall.

| | macOS, Linux | Windows |
| --- | --- | --- |
| Python ohne venv | `python3` | `python` |
| venv anlegen | `python3 -m venv .venv` | `python -m venv .venv` |
| venv aktivieren | `source .venv/bin/activate` | `.venv\Scripts\Activate.ps1` |
| Datei herunterladen | `curl` | `curl.exe` |
| Datei kopieren | `cp` | `Copy-Item` oder `cp` |

Eine venv ist eine eigene Python-Umgebung für ein Projekt. Ist sie aktiv, steht `(.venv)` vor der Eingabezeile, und `python` gilt auf allen Systemen.

## 1. VS Code und Copilot

1. Installiere VS Code von <https://code.visualstudio.com/>.
2. Melde VS Code über das Kontosymbol unten links mit dem GitHub-Konto an, das die Copilot-Lizenz hat.
3. Öffne den Chat und frage: „Was ist eine JSON-Datei?“

**Prüfung:** Der Chat antwortet. Unter dem Eingabefeld lassen sich **Ask**, **Plan** und **Agent** auswählen.

### JetBrains-IDEs

1. Installiere in IntelliJ oder PyCharm das Plugin [GitHub Copilot](https://plugins.jetbrains.com/plugin/17718-github-copilot) und melde es an.
2. Installiere VS Code zusätzlich. Die Hooks in Modul 8 gibt es in JetBrains noch nicht.

### Freigaben in Firmenkonten

Eine Organisation kann Funktionen sperren. Für den Kurs nötig: Agent-Modus, MCP-Server von Drittanbietern und Hooks. Sind MCP oder Hooks gesperrt, zeigt das Handout in Modul 8 jeweils einen zweiten Weg.

## 2. Python

Installiere Python von <https://www.python.org/downloads/>. Windows: Haken bei „Add python.exe to PATH“ setzen.

```bash
python3 --version
```

**Prüfung:** Ein neues Terminal meldet 3.12 oder höher. Windows: `python --version`.

## 3. Node.js

Installiere die LTS-Version von <https://nodejs.org/>.

```bash
node --version
npx --version
```

**Prüfung:** `node` meldet 22.12 oder höher.

## 4. JDK

Installiere ein JDK ab Version 17, zum Beispiel von <https://adoptium.net/>.

```bash
javac -version
```

**Prüfung:** `javac` meldet 17 oder höher. Meldet nur `java` eine Version, fehlt das JDK.

## 5. PowerShell 7 und Pester

Windows PowerShell 5 ist vorinstalliert, hier ist PowerShell 7 gemeint. Anleitung: [PowerShell installieren](https://learn.microsoft.com/en-us/powershell/scripting/install/installing-powershell)

| System | Befehl |
| --- | --- |
| macOS | `brew install powershell` oder das `.pkg` aus der Anleitung |
| Windows | `winget install --id Microsoft.PowerShell --source winget` |

Pester danach auf allen Systemen gleich:

```bash
pwsh -Command "Install-Module Pester -RequiredVersion 5.7.1 -Scope CurrentUser -Force -SkipPublisherCheck"
pwsh -Command "Get-Module Pester -ListAvailable | Select-Object Version"
```

**Prüfung:** Die Ausgabe nennt `5.7.1`.

## 6. OpenSpec

```bash
npm install -g @fission-ai/openspec@1.3.1
openspec --version
```

**Prüfung:** Die Ausgabe ist `1.3.1`. Neuere Versionen legen teils andere Dateien an, der Kurs ist mit 1.3.1 geprüft.

Globale Installation gesperrt: überall `npx -y @fission-ai/openspec@1.3.1` statt `openspec` schreiben.

## 7. Kursunterlagen und FocusList

1. Lade die Kursunterlagen herunter und entpacke sie.
2. Öffne ein Terminal in diesem Ordner und erzeuge das Startprojekt:

   ```bash
   python3 project/focuslist/catch_up.py m02 $HOME/kurs/focuslist
   ```

3. Öffne `$HOME/kurs/focuslist` in der IDE und folge dem Abschnitt „Start“ in der `README.md`.
4. Lade einmal den Browser für die automatischen Tests herunter, mit aktiver venv:

   ```bash
   python -m pip install pytest-playwright
   python -m playwright install chromium
   ```

**Prüfung:** <http://127.0.0.1:5000> zeigt drei Aufgaben, `python -m pytest` meldet `1 passed`.

## Netzwerkzugriffe

| Adresse | Wofür |
| --- | --- |
| `pypi.org`, `files.pythonhosted.org` | Python-Pakete, `pip-audit` |
| `registry.npmjs.org` | Node-Pakete, OpenSpec, Playwright-MCP |
| `cdn.playwright.dev` | Browser für die Tests |
| `repo1.maven.org` | JUnit-Konsole |
| `www.powershellgallery.com` | Pester |
| `127.0.0.1`, Ports 5000 und 5050 | FocusList und Staging, nur lokal |

Hinter einem Proxy die Proxy-Einstellungen für `pip` und `npm` setzen.

## Typische Fehler

| Symptom | Ursache | Lösung |
| --- | --- | --- |
| `python: command not found` | macOS und Linux nennen es `python3` | `python3` verwenden oder venv aktivieren |
| „Ausführung von Skripts ist deaktiviert“ | Sperre in Windows | `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`, einmalig |
| `npm ERR! network` | Proxy oder Firewall | `npm config set proxy …` |
| `EACCES` bei `npm install -g` | keine Rechte für globale Pakete | `npx`-Variante aus Schritt 6 |
| `Address already in use` | Port 5000 belegt, auf macOS oft durch AirPlay | `flask --app focuslist run --debug --port 5001` |
| Chat bietet kein **Agent** an | Richtlinie der Organisation | Administration fragen |
