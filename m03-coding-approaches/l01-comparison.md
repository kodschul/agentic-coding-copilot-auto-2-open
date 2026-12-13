# Lab 3.1: Vibecoding und Agentic Coding im Vergleich

**Leitfragen:**

<details>
<summary>Wann reicht ein schneller Prototyp, wann nicht?</summary>

Er reicht, um eine Idee zu zeigen und danach wegzuwerfen. Er reicht nicht, sobald der Code bleibt, andere daran arbeiten oder echte Nutzer Daten eingeben.

</details>

<details>
<summary>Was passiert nach einem halben Jahr mit Code, den niemand gelesen hat?</summary>

Niemand weiß, warum er so aussieht. Jede Änderung wird zum Risiko, und Fehler fallen erst auf, wenn sie Schaden anrichten.

</details>

- Vibecoding: Ergebnis per Prompt beschreiben, alles annehmen, nur im Browser prüfen.
- Agentic Coding: derselbe Agent, aber mit Regeln und Prüfungen aus dem Repo. Der Mensch nimmt ab.

## Begriffe

| Begriff | Bedeutung |
| --- | --- |
| Vibecoding | Software nur über Prompts bauen, ohne den Code zu lesen |
| Prototyp | schnelle, unfertige Version, die eine Idee zeigt |
| Leitplanken | alles, was den Agenten lenkt oder begrenzt: Regeln, Tests, automatische Prüfungen |

## Herkunft des Begriffs Vibecoding

Andrej Karpathy, Mitgründer von OpenAI, prägte den Begriff am 02.02.2025 auf X: „I ‚Accept All‘ always, I don't read the diffs anymore“. Er nannte es selbst „not too bad for throwaway weekend projects“. Collins English Dictionary wählte „vibe coding“ zum Wort des Jahres 2025.

Quellen: [Karpathy auf X, 02.02.2025](https://x.com/karpathy/status/1886192184808149383), [Wikipedia: Vibe coding](https://en.wikipedia.org/wiki/Vibe_coding), abgerufen am 07.11.2026.

![ChatGPT-Antwort auf den Ein-Satz-Prompt „Write a Javascript function to shuffle a deck of cards“: fertiger Code mit Erklärung](https://thumb.wikimedia.org/wikipedia/commons/thumb/b/b0/ChatGPT_vibe_coding.png/500px-ChatGPT_vibe_coding.png)
_Quelle: Wikimedia Commons, „ChatGPT vibe coding.png“ (https://commons.wikimedia.org/wiki/File:ChatGPT_vibe_coding.png), Public Domain, abgerufen am 07.11.2026._

Ein Satz genügt für lauffähigen Code. Ob er zum eigenen Projekt passt, prüft dabei niemand.

## Ablauf beider Wege

```mermaid
flowchart LR
    I["Idee"] --> V["Vibecoding:<br/>Prompt, annehmen,<br/>Browser ansehen"]
    I --> A["Agentic Coding:<br/>Prompt und Regeln,<br/>Tests, Diff lesen"]
    V --> VE["schnell sichtbar,<br/>Code ungeprüft"]
    A --> AE["etwas Aufwand vorher,<br/>Code bleibt wartbar"]
```

| | Vibecoding | Agentic Coding |
| --- | --- | --- |
| Eingabe | ein Prompt | Prompt und Regeln aus dem Repo |
| Aufbau, Namen, Fehlerfälle | entscheidet der Agent still | stehen in den Regeln |
| Prüfung | Blick in den Browser | Tests, Diff, Review |
| zweiter Versuch | anderes Ergebnis | ähnliches Ergebnis |
| geeignet für | Prototyp, Demo, Wegwerf-Skript | Team-Code, Produktion |

## Vier Fragen für die Wahl des Weges

Ein einziges Ja genügt für den agentischen Weg:

1. Lebt der Code länger als ein paar Tage?
2. Arbeiten andere daran mit?
3. Verarbeitet er echte Nutzerdaten oder läuft er im Internet?
4. Kostet ein Fehler Geld, Daten oder Vertrauen?

| Situation | Weg | Grund |
| --- | --- | --- |
| Klickdummy für ein Gespräch morgen früh | Vibecoding | wird weggeworfen |
| Login-Seite für eine Firmen-App | agentisch | Nutzerdaten, mehrere Teams |
| Rechnungen werden doppelt verschickt | agentisch | der Fehler kostet Geld |

Wird aus dem Klickdummy ein Produkt, beginnt der agentische Weg: erst Regeln und Tests, dann weiterbauen.

## Fazit

- Beide Wege nutzen denselben Agenten. Der Unterschied liegt in Regeln und Prüfung.
- Vibecoding ist für Prototypen in Ordnung, für bleibenden Code nicht.
