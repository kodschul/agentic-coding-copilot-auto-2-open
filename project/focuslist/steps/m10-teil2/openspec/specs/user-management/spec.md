# user-management Specification

## Purpose
Anmeldung, Rollen und Verwaltung der Benutzer in der FocusList.

## Requirements
### Requirement: Anmeldung
Das System SHALL Seiten und API nur aktiven Benutzern mit richtigem Namen und Passwort zeigen.

#### Scenario: Richtige Anmeldung
- **WHEN** ein aktiver Benutzer Namen und Passwort richtig eingibt
- **THEN** zeigt das System die Aufgabenliste und den Namen im Kopf der Seite

#### Scenario: Falsche Anmeldung
- **WHEN** der Name unbekannt oder das Passwort falsch ist
- **THEN** antwortet das System in beiden Fällen mit 401 und „Name oder Passwort ist falsch.“

#### Scenario: Seite ohne Anmeldung
- **WHEN** jemand ohne Anmeldung eine Seite öffnet
- **THEN** leitet das System zur Anmeldung weiter

#### Scenario: API ohne Anmeldung
- **WHEN** jemand ohne Anmeldung `/api/tasks` aufruft
- **THEN** antwortet das System mit 401

#### Scenario: Abmelden
- **WHEN** ein Benutzer auf „Abmelden“ klickt
- **THEN** führt der nächste Seitenaufruf zur Anmeldung

### Requirement: Sichere Passwörter
Das System SHALL Passwörter nur als Hash speichern und mindestens 10 Zeichen verlangen.

#### Scenario: Gespeicherte Daten
- **WHEN** ein Benutzer angelegt wird
- **THEN** enthält `data/users.json` das Passwort nicht im Klartext

#### Scenario: Zu kurzes Passwort
- **WHEN** das Passwort 9 Zeichen hat
- **THEN** lehnt das System das Anlegen mit einer Meldung ab

### Requirement: Benutzer verwalten
Das System SHALL die Seite „Benutzer“ nur der Rolle `admin` zeigen. Admins legen dort Benutzer an, ändern Rollen und schalten Konten aus und ein.

#### Scenario: Mitglied öffnet die Seite
- **WHEN** ein Benutzer mit der Rolle `member` `/users` öffnet
- **THEN** antwortet das System mit 403

#### Scenario: Benutzer anlegen
- **WHEN** ein Admin einen freien Namen, ein gültiges Passwort und eine Rolle absendet
- **THEN** steht der Benutzer in der Liste und kann sich anmelden

#### Scenario: Name schon vergeben
- **WHEN** ein Admin einen vorhandenen Namen absendet
- **THEN** antwortet das System mit 400 und legt niemanden an

#### Scenario: Konto deaktivieren
- **WHEN** ein Admin ein Konto deaktiviert
- **THEN** verliert dieser Benutzer bei der nächsten Anfrage den Zugriff

#### Scenario: Letzter Admin
- **WHEN** der letzte aktive Admin deaktiviert oder zum Mitglied gemacht werden soll
- **THEN** lehnt das System ab und ändert nichts

