# Cheatsheet Modul 6: Security und Performance

Stand: 12/2026

## Prüfbefehle

| Befehl | Prüft |
| --- | --- |
| `python -m bandit -q -r focuslist` | Quelltext (SAST) |
| `python -m pip_audit -r requirements.txt` | Pakete |
| `python tools/dast_probe.py` | laufende App, vier Proben (DAST) |
| `docker run -t ghcr.io/zaproxy/zaproxy:stable zap-baseline.py -t <Adresse>` | laufende App mit OWASP ZAP |
| `python tools/measure.py <Adresse>` | Antwortzeit und Seitengröße |

## OWASP Top 10:2025

| Nr. | Risiko | Nr. | Risiko |
| --- | --- | --- | --- |
| A01 | Broken Access Control | A06 | Insecure Design |
| A02 | Security Misconfiguration | A07 | Authentication Failures |
| A03 | Software Supply Chain Failures | A08 | Software or Data Integrity Failures |
| A04 | Cryptographic Failures | A09 | Security Logging and Alerting Failures |
| A05 | Injection | A10 | Mishandling of Exceptional Conditions |

## Sichere Muster in Flask

| Problem | Muster |
| --- | --- |
| XSS | `{{ wert }}` ohne `\|safe` |
| Eingaben | `tasks.validate()` in jeder speichernden Route, sonst 400 |
| Schlüssel | `os.environ.get("FOCUSLIST_SECRET")`, Wert in `.env` |
| Debug | nur `--debug` beim lokalen Start |
| unbekannte Nummer | `abort(404)` |

## Vom Befund zur Korrektur

1. `/security-checker` → Bericht
2. Probe ausführen: rot
3. Beheben, hohe Schwere zuerst
4. Test je Befund mit `/test-writer`
5. Probe wiederholen: grün

## Performance

| Schritt | Werkzeug |
| --- | --- |
| realistische Datenmenge | `tools/seed_tasks.py` |
| messen | `tools/measure.py`, Median |
| Ursache belegen | `cProfile` |
| ändern, erneut messen | gleiche Daten, gleicher Befehl |
