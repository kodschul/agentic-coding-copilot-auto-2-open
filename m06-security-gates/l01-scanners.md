# Lab 6.1: SAST, DAST und OWASP Top 10

**Leitfragen:**

<details>
<summary>Woran erkennt man eine Lücke, ohne das Programm zu starten?</summary>

An Mustern im Quelltext: ein Passwort in einer Variable, ein abgeschalteter Schutz, ein veraltetes Paket. Ein Werkzeug findet solche Muster in Sekunden.

</details>

<details>
<summary>Was sieht ein Angreifer von außen, was im Quelltext nicht auffällt?</summary>

Das tatsächliche Verhalten: wie die App auf unsinnige Eingaben antwortet, welche Seiten offen sind, welche Fehlermeldungen zu viel verraten.

</details>

- Drei Prüfungen ergänzen sich: Code lesen, Pakete nachschlagen, laufende App angreifen.
- Scanner sind schnell und übersehen trotzdem viel.
- Die OWASP Top 10 ordnen jeden Fund ein.

## Begriffe

| Begriff | Bedeutung |
| --- | --- |
| OWASP | gemeinnützige Organisation für sichere Software |
| SAST | statischer Test: liest den Quelltext, ohne ihn zu starten |
| DAST | dynamischer Test: schickt Angriffe an die laufende App |
| Abhängigkeits-Check | vergleicht installierte Pakete mit einer Liste bekannter Lücken |
| `bandit` | SAST-Werkzeug für Python |
| `pip-audit` | Abhängigkeits-Check für Python-Pakete |
| OWASP ZAP | kostenloses DAST-Werkzeug |

## Drei Prüfverfahren im Vergleich

Wie bei einem Haus: den Bauplan lesen, die Rückrufliste der Türschlösser prüfen, an allen Türen rütteln.

| Verfahren | Werkzeug im Kurs | Findet | Übersieht |
| --- | --- | --- | --- |
| SAST | `bandit` | feste Passwörter, gefährliche Funktionen | Fehler in der Fachlogik, HTML-Vorlagen |
| Abhängigkeits-Check | `pip-audit` | Pakete mit bekannten Lücken | Fehler im eigenen Code |
| DAST | OWASP ZAP | fehlende Schutzeinstellungen, XSS | Code, den die Angriffe nicht erreichen |

Andere Sprachen haben dieselben Werkzeugarten, z. B. SpotBugs mit Find Security Bugs für Java und `dotnet list package --vulnerable` für .NET.

## OWASP Top 10:2025

Die Liste fasst die häufigsten Risiken in Web-Apps zusammen. Quelle: [OWASP Top 10:2025](https://top10.owasp.org/2025/), abgerufen am 13.12.2026

| Nr. | Risiko | Einfach gesagt |
| --- | --- | --- |
| A01 | Broken Access Control | jemand sieht oder ändert, was er nicht darf |
| A02 | Security Misconfiguration | unsichere Einstellung, z. B. Debug-Modus an |
| A03 | Software Supply Chain Failures | unsichere fremde Pakete |
| A04 | Cryptographic Failures | Passwörter oder Schlüssel schlecht geschützt |
| A05 | Injection | Eingabe wird als Befehl ausgeführt, z. B. XSS |
| A06 | Insecure Design | Regel fehlt schon in der Planung |
| A07 | Authentication Failures | Anmeldung lässt sich umgehen |
| A08 | Software or Data Integrity Failures | Änderungen an Code oder Daten bleiben unbemerkt |
| A09 | Security Logging and Alerting Failures | Angriffe werden nicht bemerkt |
| A10 | Mishandling of Exceptional Conditions | Fehlerfälle falsch behandelt |

![Zuordnung der OWASP-Top-10-Kategorien von 2021 zu 2025: Injection wandert von A03 auf A05, neu sind Software Supply Chain Failures (A03) und Mishandling of Exceptional Conditions (A10)](https://top10.owasp.org/2025/assets/2025-mappings.png)
_Quelle: OWASP Top 10:2025, Introduction (https://top10.owasp.org/2025/0x00_2025-Introduction/), OWASP Top 10 Team, CC BY 3.0, abgerufen am 07.11.2026._

Ältere Anleitungen nutzen die Nummern von 2021. Deshalb immer die Jahreszahl mit angeben.

## `bandit` auf FocusList v2

```bash
python -m bandit -q -r focuslist
```

![Terminal: bandit meldet „Possible hardcoded password: 'dev'“ in focuslist/__init__.py, Zeile 13, Schwere Low](../assets/images/m06/bandit.png)
_Quelle: eigener Screenshot, FocusList v2, 13.12.2026._

| Angabe | Bedeutung |
| --- | --- |
| `Severity: Low` | Einschätzung der Schwere durch das Werkzeug |
| `Confidence: Medium` | wie sicher sich das Werkzeug ist |
| `Location` | Datei, Zeile und Spalte |

Das Werkzeug stuft den Fund als niedrig ein. Für FocusList ist er hoch: Mit diesem Schlüssel unterschreibt Flask seine Cookies. Wer ihn kennt, kann sie fälschen. Die Einordnung bleibt Aufgabe des Menschen.

Nicht gemeldet werden das XSS-Problem im Template, der Debug-Modus in `run.py` und das ungeprüfte Formular.

## `pip-audit` auf eine alte Paketliste

`tools/requirements-alt.txt` ist die Paketliste einer älteren FocusList. Sie wird nur geprüft, nie installiert:

```bash
python -m pip_audit -r tools/requirements-alt.txt
```

```text
Found 17 known vulnerabilities in 3 packages
Name          Version ID              Fix Versions
------------- ------- --------------- ------------
flask         3.0.0   PYSEC-2026-2151 3.1.3
werkzeug      3.0.1   PYSEC-2026-4312 3.1.9
python-dotenv 1.2.1   PYSEC-2026-2270 1.2.2
…
```

Ausgabe vom 13.12.2026, gekürzt. `Fix Versions` nennt die erste Version ohne die Lücke. Zu jeder `ID` gibt es eine Beschreibung in der [OSV-Datenbank](https://osv.dev/list?ecosystem=PyPI).

## OWASP ZAP gegen die laufende App

ZAP läuft in Docker, einem Programm für abgeschottete Umgebungen. Der Baseline-Scan ruft alle Seiten auf und prüft die Antworten, ohne aktiv anzugreifen. Quelle: [ZAP Baseline Scan](https://www.zaproxy.org/docs/docker/baseline-scan/), abgerufen am 13.12.2026

```bash
flask --app focuslist run --host 0.0.0.0
docker run -t ghcr.io/zaproxy/zaproxy:stable zap-baseline.py -t http://host.docker.internal:5000
```

- `host.docker.internal` ist aus Docker Desktop heraus der eigene Rechner.
- `--host 0.0.0.0` öffnet die App für das Netzwerk: nur für den Scan, ohne `--debug`, danach stoppen.
- Nur eigene Systeme scannen. Fremde Adressen ohne Erlaubnis zu prüfen ist strafbar.

## Typische Fehler

| Symptom | Ursache | Lösung |
| --- | --- | --- |
| `No module named bandit` | venv nicht aktiv | venv aktivieren |
| `pip-audit` meldet einen Netzwerkfehler | Proxy oder Firewall | Proxy-Variablen setzen oder die Ausgabe oben verwenden |

## Übung

**Dauer:** ca. 15 Minuten · **Start:** FocusList v2 · **Referenz:** Ausgaben oben

Für einen neuen Einstieg mit Stand v2 im Ordner der Kursunterlagen ausführen, danach „Start“ in der `README.md`. In späteren Befehlen dann `focuslist-m06` statt `focuslist` schreiben:

```bash
python3 project/focuslist/catch_up.py m06 $HOME/kurs/focuslist-m06
```

1. Kopiere die Vorlagen, Ausführung im Ordner der Kursunterlagen:

   ```bash
   python3 project/focuslist/catch_up.py vorlagen m06 $HOME/kurs/focuslist
   ```

2. Führe im Projektordner `bandit` aus.
3. Führe `pip-audit` auf `tools/requirements-alt.txt` aus.
4. Öffne eine neue Sitzung in **Ask**, füge beide Ausgaben ein und frage: „Erkläre jeden Fund in einem Satz und ordne ihn einer Nummer der OWASP Top 10:2025 zu.“
5. Hebe in `requirements-alt.txt` die drei Versionen auf den höchsten Wert der Spalte `Fix Versions` an und prüfe erneut.

**Checkpoint:** `pip-audit` meldet `No known vulnerabilities found`. Der `bandit`-Fund bleibt stehen, Lab 6.2 behebt ihn.

<details>
<summary>Lösungsweg</summary>

| Fund | OWASP |
| --- | --- |
| fester Schlüssel `"dev"` | A04 Cryptographic Failures (auch A02 vertretbar) |
| veraltete Pakete | A03 Software Supply Chain Failures |

Versionen ohne bekannte Lücke am 13.12.2026:

```text
flask==3.1.3
werkzeug==3.1.9
python-dotenv==1.2.4
```

`werkzeug` ist das Paket, auf dem Flask aufbaut. Neue Lücken kommen laufend dazu; meldet `pip-audit` später weitere Funde, gilt wieder die Spalte `Fix Versions`.

</details>

## Fazit

- SAST liest, DAST greift an, der Abhängigkeits-Check schlägt nach.
- Ein sauberer Scan heißt „keine bekannten Muster gefunden“, nicht „sicher“.
- Schwere und Reihenfolge entscheidet ein Mensch.
