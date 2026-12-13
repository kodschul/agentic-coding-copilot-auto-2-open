# Lab 5.3: C# nach Java, Tests mit JUnit und Pester

**Leitfragen:**

<details>
<summary>Woran merkt man, dass eine Übersetzung dasselbe tut wie das Original?</summary>

Gleiche Eingaben liefern gleiche Ergebnisse. Eine Liste solcher Paare, als Tests geschrieben, beweist es besser als ein Vergleich der Zeilen.

</details>

<details>
<summary>Was lässt sich zwischen zwei Sprachen nicht eins zu eins übertragen?</summary>

Oft das Verhalten bei fehlenden Werten, beim Entfernen von Leerzeichen und beim Zählen von Zeichen. Der Code sieht gleich aus und reagiert trotzdem anders.

</details>

- Die Regeln für Aufgaben (Titel, Priorität) gibt es bereits in einem älteren .NET-Dienst. Gebraucht werden sie in Java.
- Übertragen wird Verhalten, nicht Zeile für Zeile. Tests beweisen die Gleichheit.
- Das Testmuster aus `pytest` gilt in jeder Sprache.

## Begriffe

| Begriff | Bedeutung |
| --- | --- |
| .NET, C# | Plattform und Sprache von Microsoft, vergleichbar mit Java |
| JUnit | Testwerkzeug für Java |
| PowerShell | Kommandozeile und Skriptsprache, läuft auf Windows, macOS und Linux |
| Pester | Testwerkzeug für PowerShell |
| `null` | „kein Wert“ in C# und Java, in Python `None` |
| JAR | Java-Programm in einer Datei |

Vorkenntnisse in C#, Java oder PowerShell sind nicht nötig. Den Code schreibt der Agent, die Tests sagen, ob er stimmt.

## Regeln aus `TaskRules.cs`

```csharp
public static List<string> Validate(string? title, string? priority)
{
    var errors = new List<string>();
    var cleaned = (title ?? "").Trim();

    if (cleaned.Length == 0)
        errors.Add("Der Titel darf nicht leer sein.");
    else if (cleaned.Length > MaxTitle)
        errors.Add($"Der Titel darf höchstens {MaxTitle} Zeichen lang sein.");

    if (priority is null || Array.IndexOf(Priorities, priority) < 0)
        errors.Add("Die Priorität muss niedrig, mittel oder hoch sein.");

    return errors;
}
```

`title ?? ""` bedeutet: Ist der Titel `null`, nimm einen leeren Text. Das Ergebnis ist eine Liste aller Verstöße, eine leere Liste heißt „gültig“.

## Sieben Regelfälle als Vertrag

| Titel | Priorität | Erwartung |
| --- | --- | --- |
| `Bericht schreiben` | `high` | gültig |
| drei Leerzeichen | `low` | Titel leer |
| `null` | `low` | Titel leer |
| 100 Zeichen | `low` | gültig |
| 101 Zeichen | `low` | Titel zu lang |
| `Test` | `dringend` | Priorität ungültig |
| `Test` | `null` | Priorität ungültig |

## Fallen beim Übertragen

| Stelle | C# | Java |
| --- | --- | --- |
| Leerzeichen entfernen | `Trim()` | `strip()`; das ältere `trim()` übersieht manche Unicode-Leerzeichen |
| `null` in einer Menge suchen | `Array.IndexOf` liefert „nicht gefunden“ | `Set.of(…).contains(null)` bricht mit einem Fehler ab |
| fehlender Titel | `title ?? ""` | `title == null ? "" : title` |

Die zweite Zeile ist tückisch: Der Code lässt sich übersetzen und stürzt erst bei einer fehlenden Priorität ab. Genau das prüft der siebte Regelfall.

## Ein Testmuster in drei Sprachen

`pytest` (Python):

```python
def test_titel_mit_101_zeichen_ist_zu_lang():
    _, errors = validate("x" * 101, "low")
    assert errors == [TITLE_LONG]
```

JUnit (Java):

```java
@Test
void titelMit101ZeichenIstZuLang() {
    assertEquals(List.of(TOO_LONG), TaskRules.validate("x".repeat(101), "low"));
}
```

Pester (PowerShell), hier für das Sicherungsskript `backup-tasks.ps1`:

```powershell
It "legt eine Kopie mit gleichem Inhalt an" {
    $copy = & $script -Source $source -Target $target

    Test-Path $copy | Should -BeTrue
}
```

`assert`, `assertEquals` und `Should` bedeuten dasselbe: Das Ergebnis muss stimmen, sonst ist der Test rot. `backup-tasks.ps1` kopiert die Aufgabendatei mit Zeitstempel in den Ordner `backups`.

## Typische Fehler

| Symptom | Ursache | Lösung |
| --- | --- | --- |
| `NullPointerException` | `contains(null)` auf `Set.of(…)` | zuerst `priority == null` prüfen |
| `javac` nicht gefunden | nur Java-Laufzeit, kein JDK | JDK 17 oder neuer installieren |
| `pwsh` nicht gefunden | nur Windows PowerShell 5 installiert | PowerShell 7 installieren |
| `-Output` unbekannt in `Invoke-Pester` | alte Pester-Version 3 | Pester 5 installieren (siehe Setup) |
| Umlaute falsch dargestellt | Zeichensatz unter Windows | `javac -encoding UTF-8 …` |

## Übung

**Dauer:** ca. 22 Minuten · **Start:** FocusList v1 mit den Vorlagen aus Lab 5.2 · **Referenz:** `project/focuslist/steps/m05/cross-language/` und `…/scripts/`

1. Lade die JUnit-Konsole im Projektordner herunter (Windows: `curl.exe`). Eine Datei genügt, kein Build-Werkzeug nötig:

   ```bash
   curl -L --create-dirs -o cross-language/lib/junit.jar https://repo1.maven.org/maven2/org/junit/platform/junit-platform-console-standalone/1.13.4/junit-platform-console-standalone-1.13.4.jar
   ```

2. Sende in **Agent**:

   ```text
   Übertrage cross-language/TaskRules.cs nach cross-language/TaskRules.java.
   Verhalten gleich, nicht Zeile für Zeile. Achte auf null und Leerzeichen.
   Java 17, ohne package, Methode validate(String title, String priority).
   Ergänze danach die fehlenden Tests in TaskRulesTest.java laut Kommentar.
   ```

3. Führe die Tests aus:

   ```bash
   cd cross-language
   javac -encoding UTF-8 -cp lib/junit.jar -d out TaskRules.java TaskRulesTest.java
   java -jar lib/junit.jar execute --class-path out --scan-class-path --disable-banner
   cd ..
   ```

4. Sende: „Ergänze in `scripts/backup-tasks.Tests.ps1` den fehlenden zweiten Test nach dem Muster des ersten.“
5. Führe Pester aus:

   ```bash
   pwsh -Command "Invoke-Pester scripts -Output Detailed"
   ```

**Checkpoint nach 15 Minuten:** JUnit meldet `7 tests successful`. Am Ende meldet Pester `Tests Passed: 2`.

![Terminal: JUnit führt sieben Tests der Klasse TaskRulesTest aus, alle mit Haken](../assets/images/m05/junit.png)
_Quelle: eigener Screenshot, FocusList v2, 13.12.2026._

![Terminal: Pester führt zwei Tests für backup-tasks aus, beide grün](../assets/images/m05/pester.png)
_Quelle: eigener Screenshot, FocusList v2, 13.12.2026._

<details>
<summary>Lösungsweg</summary>

Kern von `TaskRules.java`:

```java
String cleaned = title == null ? "" : title.strip();

if (cleaned.isEmpty()) {
    errors.add("Der Titel darf nicht leer sein.");
} else if (cleaned.length() > MAX_TITLE) {
    errors.add("Der Titel darf höchstens " + MAX_TITLE + " Zeichen lang sein.");
}
if (priority == null || !PRIORITIES.contains(priority)) {
    errors.add("Die Priorität muss niedrig, mittel oder hoch sein.");
}
```

Zweiter Pester-Test:

```powershell
It "bricht ab, wenn die Quelldatei fehlt" {
    { & $script -Source "gibt-es-nicht.json" -Target $target } | Should -Throw "Datei nicht gefunden*"
}
```

Ohne Java oder PowerShell auf dem Rechner: die Dateien trotzdem erzeugen lassen und mit der Referenz vergleichen.

</details>

## Fazit

- Erst den Vertrag aus Fällen festlegen, dann übertragen lassen.
- `null`, Leerzeichen und Zeichenlänge sind die üblichen Fallen.
- `pytest`, JUnit und Pester unterscheiden sich nur in der Schreibweise.
