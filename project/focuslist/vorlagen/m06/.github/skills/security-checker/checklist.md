# Checkliste Web-Sicherheit

Auswahl aus den OWASP Top 10:2025 für eine kleine Flask-App.

## Ausgabe im HTML (A05 Injection)

- [ ] LÜCKE: Was darf bei Werten aus Formularen oder der URL nicht im Template stehen?
- [ ] Probe: Titel `<script>alert(1)</script>` erscheint als Text.

## Eingaben (A05 Injection, A06 Insecure Design)

- [ ] LÜCKE: Womit prüft jede Route, die speichert, ihre Eingaben?
- [ ] Filter und Seitenzahlen akzeptieren nur erlaubte Werte.

## Konfiguration und Secrets (A02 Security Misconfiguration, A04 Cryptographic Failures)

- [ ] LÜCKE: Wo dürfen Schlüssel und Passwörter stehen, wo nicht?
- [ ] Kein `debug=True` im Code.

## Zugriffsrechte (A01 Broken Access Control)

- [ ] Unbekannte IDs liefern 404.
- [ ] Gibt es eine Anmeldung: Jede Seite und jede API-Route prüft sie, Verwaltungsseiten prüfen die Rolle.
- [ ] Ohne Anmeldung: als Befund `niedrig` nennen, bevor die App ins Netz geht.

## Pakete (A03 Software Supply Chain Failures)

- [ ] `pip-audit -r requirements.txt` meldet keine bekannte Lücke.
