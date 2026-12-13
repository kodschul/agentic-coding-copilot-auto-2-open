# Lab 10.2: Praxis: User Management mit dem Agenten-Team in 90 Minuten

**Leitfragen:**

<details>
<summary>Wer sollte eine Spec freigeben, bevor gebaut wird?</summary>

Wer das Feature am Ende abnimmt, zusammen mit jemandem, der die Technik kennt. Der Agent schlägt nur vor.

</details>

<details>
<summary>Was darf ein angemeldeter Nutzer nie sehen oder ändern?</summary>

Passwörter anderer, die eigene Rolle und Seiten, die nur für Admins gedacht sind. Den Link auszublenden reicht nicht, der Server muss prüfen.

</details>

- Alle Bausteine aus beiden Tagen arbeiten an einem Feature zusammen.
- Zwei Teile, jeder für sich lauffähig: zuerst Anmelden, dann Verwalten.
- Ergebnis: FocusList v7, die fertige App.

## Begriffe

| Begriff | Bedeutung |
| --- | --- |
| Hash | Prüfwert eines Passworts; lässt sich vergleichen, aber nicht zurückrechnen |
| Werkzeug | Python-Paket, kommt mit Flask; kann Passwörter hashen |
| Cookie | kleiner Text, den der Browser bei jeder Anfrage mitschickt |
| Sitzung (Session) | Zeitraum zwischen Anmelden und Abmelden |
| Rolle | Bündel von Rechten: `admin` oder `member` |

## Sichere Vorgaben für Anmeldung und Rollen

| Vorgabe | Grund |
| --- | --- |
| Passwort nur als Hash speichern | wer die Datei stiehlt, hat noch kein Passwort |
| fertige Funktion nutzen, nichts selbst erfinden | eigene Verschlüsselung geht fast immer schief |
| im Cookie steht nur der Name | Rolle wird bei jeder Anfrage frisch gelesen |
| alles gesperrt, Ausnahmen in einer Liste | eine vergessene Route ist zu statt offen |

Anlegen und Prüfen sind zwei Aufrufe:

```python
from werkzeug.security import check_password_hash, generate_password_hash

user["password_hash"] = generate_password_hash(password)
check_password_hash(user["password_hash"], eingabe)   # True oder False
```

Die Sperre steht an einer einzigen Stelle, in `auth.py`:

```python
PUBLIC = ("static", "auth.login", "auth.login_submit")

@bp.before_app_request
def require_login():
    if request.endpoint in PUBLIC:
        return None
    ...
```

`before_app_request` läuft vor jeder Anfrage an die App.

## Einsatz der Bausteine in 90 Minuten

| Schritt | Minuten | Baustein |
| --- | --- | --- |
| Spec | 15 | OpenSpec, Freigabe durch einen Menschen |
| Teil 1: Anmelden | 25 | `feature-lead`, `tester`, `reviewer`, Hooks |
| Pause | 10 | – |
| Teil 2: Verwalten | 25 | `feature-lead`, `tester`, `reviewer`, Hooks |
| Prüfen und ausliefern | 15 | `reviewer`, `gate.py`, Browser-Agent, `release` |
| Nachbesprechung | 5 | Review-Bericht und Gate vergleichen |

Dazu kommen 5 Minuten Einführung. Die Pause zählt nicht zu den 90 Minuten.

## Typische Fehler

| Symptom | Ursache | Lösung |
| --- | --- | --- |
| Agent schreibt sofort Code | Auftrag verlangt Umsetzung | „Noch keinen Code ändern“ ergänzen |
| `openspec: command not found` | Installation fehlt oder Terminal ist älter | neues Terminal; sonst `npx -y @fission-ai/openspec@1.3.1` statt `openspec` |
| `validate` meldet fehlendes `SHALL` | Anforderung nur auf Deutsch formuliert | „Das System SHALL …“ |
| alte Tests rot mit Status 302 oder 401 | Tests sind nicht angemeldet | Testclient in `tests/conftest.py` anmelden lassen |
| E2E-Test findet das Formular nicht | Anmeldung davor fehlt | Anmeldung in den E2E-Test aufnehmen |
| keine Anmeldung möglich | noch kein Benutzer angelegt | `flask --app focuslist create-user …` |
| `feature-lead` baut beide Teile auf einmal | Auftrag ohne Grenze | „Nur Teil 1, dann stoppen“ |

## Übung: Spec

**Dauer:** ca. 15 Minuten · **Start:** FocusList v6 · **Referenz:** `project/focuslist/steps/m10-teil1/openspec/changes/add-user-management/`

1. Kopiere die Vorlagen, Ausführung im Ordner der Kursunterlagen:

   ```bash
   python3 project/focuslist/catch_up.py vorlagen m10 $HOME/kurs/focuslist
   ```

2. Richte OpenSpec im Projektordner ein und starte VS Code danach neu:

   ```bash
   openspec init --tools github-copilot
   ```

3. Sende in **Agent** den Spec-Prompt aus dem Lösungsweg.
4. Vergleiche `spec.md` mit den elf Kriterien aus Lab 10.1. Lass fehlende ergänzen.
5. Prüfe das Format:

   ```bash
   openspec validate add-user-management --strict
   ```

**Checkpoint:** Die Prüfung meldet `Change 'add-user-management' is valid`, alle elf Kriterien stehen in der Spec, und noch keine Zeile Code ist geändert.

<details>
<summary>Lösungsweg</summary>

```text
Schlage mit OpenSpec den Change "add-user-management" vor.
Grundlage ist docs/kriterien-user-management.md: Jedes Kriterium wird ein Szenario,
dazu die Vorgaben und „Nicht im Umfang“.
Noch keinen Code ändern.
```

Der Skill `openspec-propose` greift über seine Beschreibung. Alternativ `/openspec-propose` eingeben.

Kommt der eigene Vorschlag nicht zustande: Ordner `openspec/changes/add-user-management/` aus der Referenz kopieren und in `tasks.md` alle Haken `[x]` in `[ ]` ändern.

</details>

## Übung: Teil 1, Anmelden

**Dauer:** ca. 25 Minuten · **Start:** freigegebene Spec · **Referenz:** `project/focuslist/steps/m10-teil1/`

1. Öffne eine neue Sitzung, wähle `feature-lead` und sende den Prompt für Teil 1.
2. Lies jede Freigabe. Baue danach das CSS mit `npm run build:css`.
3. Lege den ersten Admin an, mit einem frei erfundenen Passwort ab 10 Zeichen:

   ```bash
   flask --app focuslist create-user anna --role admin
   ```

4. Starte die App mit `flask --app focuslist run` und teste Anmelden und Abmelden.
5. Suche das Passwort in `data/users.json`. Es darf dort nicht stehen.

**Checkpoint:** Ohne Anmeldung erscheint nur die Login-Seite, `python tools/gate.py` ist grün, Teil 1 in `tasks.md` ist abgehakt.

![FocusList: Seite „Anmelden“ mit den Feldern Name und Passwort und dem Button „Anmelden“](../assets/images/m10/login.png)
_Quelle: eigener Screenshot, FocusList v7, 13.12.2026._

<details>
<summary>Lösungsweg</summary>

```text
Setze vom OpenSpec-Change add-user-management nur Teil 1 „Anmelden“ um, dann stoppen.
Anforderungen: spec.md und design.md. Plan: tasks.md, erledigte Punkte abhaken.
Alle Seiten und /api/ sind gesperrt, Ausnahmen stehen in einer Liste.
tools/client.py, tools/dast_probe.py und der E2E-Test melden sich künftig an.
Tests über tester, Review über reviewer gegen die Szenarien der Spec.
```

Ausgabe nach Schritt 3:

```text
Passwort:
Passwort wiederholen:
Benutzer anna (admin) angelegt.
```

Teil 1 nicht fertig geworden: Stand nach Teil 1 in einem neuen Ordner herstellen und dort nach `README.md` starten.

```bash
python3 project/focuslist/catch_up.py m10-teil2 $HOME/kurs/focuslist-teil2
```

</details>

## Übung: Teil 2, Verwalten

**Dauer:** ca. 25 Minuten · **Start:** Anmeldung läuft · **Referenz:** `project/focuslist/steps/m10-teil2/`

1. Öffne eine neue Sitzung, wähle `feature-lead` und sende den Prompt für Teil 2.
2. Baue das CSS und lege mit dem Konto `anna` auf der Seite „Benutzer“ das Mitglied `ben` an.
3. Versuche, `anna` zu deaktivieren. Die App muss ablehnen.
4. Öffne ein privates Browserfenster, dort mit dem Konto `ben` die Adresse `/users` aufrufen. Erwartet ist der Status 403.
5. Deaktiviere mit `anna` das Konto `ben` und lade das private Fenster neu.

![FocusList: Seite „Benutzer“ mit Formular für Name, Passwort und Rolle; darunter anna als Admin, ben als Mitglied und carla als deaktiviertes Mitglied](../assets/images/m10/users.png)
_Quelle: eigener Screenshot, FocusList v7, 13.12.2026._

**Checkpoint:** `ben` landet nach dem Neuladen auf der Login-Seite, `anna` bleibt Admin, das Gate ist grün.

![FocusList: Seite „Benutzer“ mit der roten Meldung „Der letzte aktive Admin bleibt Admin.“; darunter anna als Admin, ben als Mitglied und carla als deaktiviertes Mitglied](../assets/images/m10/last-admin.png)
_Quelle: eigener Screenshot, FocusList v7, 13.12.2026._

<details>
<summary>Lösungsweg</summary>

```text
Setze vom OpenSpec-Change add-user-management Teil 2 „Verwalten“ um.
Anforderungen: spec.md und design.md. Plan: tasks.md, erledigte Punkte abhaken.
Der Server prüft die Rolle bei jeder Anfrage, der Link „Benutzer“ erscheint nur für Admins.
Tests über tester, Review über reviewer gegen die Szenarien der Spec.
Review-Bericht als docs/review-user-management.md speichern.
```

Die Rollenprüfung der Referenz in `admin.py` gilt für alle Routen der Seite:

```python
@bp.before_request
def require_admin():
    if g.user["role"] != "admin":
        abort(403)
```

Die fertige App zum Vergleichen:

```bash
python3 project/focuslist/catch_up.py final $HOME/kurs/focuslist-final
```

</details>

## Übung: Prüfen und ausliefern

**Dauer:** ca. 15 Minuten · **Start:** beide Teile gebaut · **Referenz:** `project/focuslist/steps/m10-teil2/docs/review-user-management.md`

1. Starte Gate und E2E-Test:

   ```bash
   python tools/gate.py
   python -m pytest e2e
   ```

2. Lass den Agenten die Anmeldung im Browser ausprobieren, Prompt im Lösungsweg.
3. Wähle `release` und liefere auf Staging aus.
4. Schließe den Change ab und zeige die gültige Spec an:

   ```bash
   openspec archive add-user-management -y
   openspec list --specs
   ```

5. Starte `python tools/dora.py` und vergleiche mit dem Stand aus Lab 9.2.

**Checkpoint:** <http://127.0.0.1:5050> verlangt eine Anmeldung, `openspec/specs/user-management/spec.md` existiert, `dora.py` zählt ein Deployment mehr. Das ist FocusList v7.

![Terminal: openspec view zeigt 1 Spec mit 3 Anforderungen, keine laufenden Changes und unter Specifications den Eintrag user-management](../assets/images/m10/openspec.png)
_Quelle: eigener Screenshot, FocusList v7, 13.12.2026._

<details>
<summary>Lösungsweg</summary>

Prompt für Schritt 2, die App läuft auf Port 5000:

```text
Öffne http://127.0.0.1:5000 im Browser. Prüfe in Handybreite (375 Pixel):
1. Ohne Anmeldung erscheint nur die Login-Seite.
2. Eine falsche Anmeldung zeigt „Name oder Passwort ist falsch.“
Berichte das Ergebnis, ändere keinen Code.
```

Das Passwort bleibt aus dem Chat heraus, deshalb testet der Agent nur die falsche Anmeldung. Die richtige prüft der E2E-Test mit einem Testkonto.

Ohne Browser-Agent genügt der E2E-Test aus Schritt 1.

Staging übernimmt beim ersten Mal die Benutzer aus `data/users.json`. Spätere Auslieferungen lassen vorhandene Konten auf Staging unverändert.

</details>

## Nachbesprechung: Funde von Review und Gate

| Prüfung | Findet | Referenzlauf |
| --- | --- | --- |
| Gate | rote Tests, zu wenig Coverage, bekannte Muster im Code | grün, 93 Tests |
| `reviewer` | fehlende Regeln, Denkfehler | falsche Anmeldungen sind nicht begrenzt (mittel) |
| Mensch | falsche Anforderungen | Spec vor dem Bau gelesen |

Der Fund des `reviewer` bleibt offen und steht in `design.md`. Vor einem Betrieb im Internet gehören eine Begrenzung der Versuche und HTTPS (verschlüsselte Verbindung) dazu.

## Fazit

- Eine freigegebene Spec ersetzt das Raten.
- Zwei lauffähige Teile sind leichter zu prüfen als ein großer.
- Status-quo-Liste: Zeile 8 ist behoben. FocusList hat eine Anmeldung.
