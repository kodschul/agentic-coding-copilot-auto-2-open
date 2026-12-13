# Lab 10.1: Erst Spec, dann Code

**Leitfragen:**

<details>
<summary>Was passiert, wenn zwei Leute unter „Benutzerverwaltung“ Verschiedenes verstehen?</summary>

Die eine baut eine Registrierung für alle, der andere eine Liste nur für Admins. Beide halten ihr Ergebnis für richtig. Ein Agent rät genauso: Was nicht gesagt ist, entscheidet er selbst.

</details>

<details>
<summary>Wie prüft man, ob ein Feature fertig ist, bevor es gebaut ist?</summary>

Mit konkreten Situationen und dem erwarteten Ergebnis, zum Beispiel: „Ein Mitglied öffnet die Benutzerseite und bekommt den Status 403.“ Jede Situation wird später ein Test.

</details>

- Je größer das Feature, desto mehr rät der Agent.
- Eine Spec hält vor dem Code fest, was gelten soll.
- OpenSpec legt diese Vereinbarung als Dateien im Projekt ab.

## Begriffe

| Begriff | Bedeutung |
| --- | --- |
| Spec (Spezifikation) | vereinbartes Verhalten eines Systems, prüfbar beschrieben |
| Akzeptanzkriterium | eine Situation mit erwartetem Ergebnis: erfüllt oder nicht |
| WHEN → THEN | Schreibweise dafür: „wenn … passiert, dann …“ |
| Spec-Driven Development | erst Spec freigeben, dann bauen, dann gegen die Spec prüfen |
| OpenSpec | kostenloses Werkzeug für diesen Ablauf: Kommandozeile und Skills |
| Change | ein Änderungsvorhaben in OpenSpec, ein eigener Ordner |

## Offene Entscheidungen im Auftrag „Baue eine Benutzerverwaltung“

| Frage | Ohne Spec | Vereinbart für FocusList |
| --- | --- | --- |
| Wer legt Konten an? | Agent rät, oft Registrierung für alle | nur Admins |
| Welche Rollen gibt es? | Agent rät | `admin` und `member` |
| Wer sieht welche Aufgaben? | Agent rät | alle dieselbe Liste |
| Was passiert mit dem letzten Admin? | wird vergessen | lässt sich nicht deaktivieren |
| Was sagt die Meldung bei falschem Namen? | verrät oft, ob es den Namen gibt | immer derselbe Text |

Ein Bauplan klärt, wo die Türen sind, bevor gemauert wird. Auf Papier kostet eine Änderung eine Minute.

## Plan-Modus, Instruction und Spec

| | Plan-Modus | `AGENTS.md` | Spec |
| --- | --- | --- | --- |
| Beschreibt | Schritte für jetzt | Regeln für immer | Verhalten eines Features |
| Liegt in | der Sitzung | dem Projekt | dem Projekt |
| Wird freigegeben von | der Person im Chat | dem Team | dem Team |

![Flussdiagramm: Projektkontext und Aufgabenkontext führen zu einem Plan, der Plan wird als Datei gespeichert, daraus entsteht mit den Coding-Richtlinien der Code](https://code.visualstudio.com/assets/docs/agents/context-engineering-guide/context-engineering-workflow.png)
_Quelle: VS Code Docs, Context engineering guide (https://code.visualstudio.com/docs/agents/guides/context-engineering-guide), Microsoft, CC BY 3.0 US, abgerufen am 07.11.2026._

Gleiche Idee in der Doku von VS Code: Zwischen Auftrag und Code liegt eine Datei, die ein Mensch lesen kann.

## OpenSpec-Ablauf: propose, apply, archive

Stand: 13.12.2026, OpenSpec 1.3.1. Quelle: [OpenSpec (GitHub)](https://github.com/Fission-AI/OpenSpec)

```mermaid
flowchart LR
    P["propose<br/>Agent schlägt<br/>Spec und Plan vor"] --> R["Mensch liest<br/>und gibt frei"]
    R --> A["apply<br/>Agenten-Team baut"]
    A --> V["prüfen<br/>Review, Gate"]
    V --> X["archive<br/>Spec gilt"]
```

| Datei im Change | Beantwortet |
| --- | --- |
| `proposal.md` | Warum, was, was nicht? |
| `specs/user-management/spec.md` | Welches Verhalten gilt? |
| `design.md` | Welche technischen Entscheidungen? |
| `tasks.md` | Welche Schritte, zum Abhaken? |

So sieht eine Anforderung in `spec.md` aus:

```markdown
### Requirement: Benutzer verwalten
Das System SHALL die Seite „Benutzer“ nur der Rolle `admin` zeigen.

#### Scenario: Mitglied öffnet die Seite
- **WHEN** ein Benutzer mit der Rolle `member` `/users` öffnet
- **THEN** antwortet das System mit 403
```

Überschriften, `SHALL` („muss“), `WHEN` und `THEN` bleiben englisch, weil OpenSpec danach sucht. Der Rest ist Deutsch.

## Akzeptanzkriterien für User Management

Teil 1, Anmelden:

| Nr. | WHEN | THEN |
| --- | --- | --- |
| 1 | Name und Passwort stimmen, Konto ist aktiv | Aufgabenliste erscheint, Name steht im Kopf |
| 2 | Name unbekannt oder Passwort falsch | beide Male 401 und „Name oder Passwort ist falsch.“ |
| 3 | Seite ohne Anmeldung öffnen | Weiterleitung zu `/login` |
| 4 | `/api/tasks` ohne Anmeldung aufrufen | 401 |
| 5 | „Abmelden“ anklicken | nächster Aufruf führt zu `/login` |
| 6 | Benutzer anlegen | `data/users.json` enthält nie das Passwort |

Teil 2, Verwalten:

| Nr. | WHEN | THEN |
| --- | --- | --- |
| 7 | `member` öffnet `/users` | 403 |
| 8 | `admin` legt einen Benutzer an | steht in der Liste und kann sich anmelden |
| 9 | Name vergeben oder Passwort kürzer als 10 Zeichen | 400 mit Meldung, niemand wird angelegt |
| 10 | `admin` deaktiviert ein Konto | dieser Benutzer verliert sofort den Zugriff |
| 11 | letzter aktiver Admin soll deaktiviert oder herabgestuft werden | abgelehnt, nichts ändert sich |

401 heißt „nicht angemeldet“, 403 heißt „angemeldet, aber nicht erlaubt“.

Nicht im Umfang: Registrierung durch Besucher, Passwort vergessen, eigene Listen pro Benutzer.

## Fazit

- Ohne Spec rät der Agent, mit Spec baut er das Vereinbarte.
- Jedes Kriterium wird ein Szenario, jedes Szenario ein Test.
- Freigegeben wird die Spec, bevor die erste Zeile Code entsteht.
