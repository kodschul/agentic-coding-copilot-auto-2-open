# Lab 1.1: LLM, Agenten-Loop und Entwicklung seit 2021

**Leitfragen:**

<details>
<summary>Warum kann eine KI gut Code schreiben, aber schlecht rechnen?</summary>

Code folgt festen Mustern, die millionenfach öffentlich vorliegen. Rechnen verlangt exakte Schritte; ein Sprachmodell sagt Zahlen nur vorher. Ein Agent löst das, indem er ein Skript schreibt und ausführt.

</details>

<details>
<summary>Was ist der Unterschied zwischen „einen Vorschlag machen“ und „es erledigen“?</summary>

Beim Vorschlag handelt der Mensch. Beim Erledigen plant die KI selbst, ändert Dateien, führt Befehle aus und prüft das Ergebnis. Der Mensch gibt Ziel und Grenzen vor und nimmt ab.

</details>

- Ein Sprachmodell sagt das nächste Textstück vorher. Es prüft nicht, ob der Text stimmt.
- Ein Agent ist ein Sprachmodell in einer Schleife mit Werkzeugen: planen → handeln → prüfen → wiederholen.
- Ziel, Grenzen und Abnahme bleiben beim Menschen.

## Agentic Coding auf einen Blick

Agentic Coding heißt: Ein KI-Agent erledigt eine Entwicklungsaufgabe selbst in Schritten. Er liest und ändert Dateien, führt Befehle aus und prüft das Ergebnis, bis das Ziel erreicht ist.

```text
Vorschlag:   Mensch tippt   →  KI ergänzt eine Zeile     →  Mensch entscheidet
Chat:        Mensch fragt   →  KI antwortet mit Code     →  Mensch kopiert und testet
Agent:       Mensch nennt Ziel und Grenzen  →  KI liest, ändert, testet  →  Mensch nimmt ab
```

Vergleich aus dem Alltag: Ein Vorschlag ist wie die Beratung im Baumarkt, montieren muss man selbst. Ein Agent ist wie ein Handwerksbetrieb: Er bekommt einen Auftrag, arbeitet selbst, fragt bei riskanten Schritten nach, und am Ende steht die Abnahme.

- Verbreitung: 84 % der Befragten nutzen KI-Werkzeuge in der Entwicklung oder planen es ([Stack Overflow Developer Survey 2025](https://survey.stackoverflow.co/2025/ai), abgerufen am 08.11.2026).
- Bekannte Beispiele (Stand: 11/2026): GitHub Copilot, Claude Code, OpenAI Codex, Cursor.
- Typische Aufgaben: Code erklären, Fehler suchen und beheben, Tests ergänzen, Feature bauen, Code umbauen.

## Begriffe

| Begriff | Bedeutung |
| --- | --- |
| LLM (Large Language Model) | Sprachmodell, das aus sehr viel Text gelernt hat, wahrscheinliche Fortsetzungen zu erzeugen |
| Token | Textstück, mit dem das Modell rechnet: ein Wort, ein Wortteil oder ein Zeichen |
| Kontextfenster | alles, was das Modell gleichzeitig sieht: Anfrage, angehängte Dateien, bisheriger Verlauf |
| Halluzination | überzeugend formulierte, aber falsche Ausgabe, z. B. eine Funktion, die es nicht gibt |
| Werkzeug (Tool) | Fähigkeit, die ein Agent aufrufen kann: Datei lesen, Datei ändern, Befehl im Terminal |
| Agent | LLM, das in einer Schleife Werkzeuge nutzt, um ein Ziel zu erreichen |

## Wie ein LLM Text erzeugt

Das Modell berechnet für jedes mögliche nächste Token eine Wahrscheinlichkeit, wählt eines, hängt es an und beginnt von vorn.

| Bisheriger Text | Nächstes Token | Wahrscheinlichkeit |
| --- | --- | --- |
| `for i in range(` | `10` | hoch |
| | `len(` | hoch |
| | `"abc"` | sehr niedrig |

Code passt gut dazu: viele öffentliche Beispiele, strenge Syntax und durch Tests prüfbar. Die Grenzen:

| Grenze | Folge | Gegenmittel |
| --- | --- | --- |
| Wissen endet an einem Datum | veraltete Funktionen und Versionen | Versionen im Projekt nennen, Doku prüfen |
| Wahrscheinlichkeit statt Wissen | Halluzination | ausführen und testen |
| begrenztes Kontextfenster | kennt nur, was im Kontext steht | passende Dateien mitgeben |
| klingt richtig, ist es aber nicht | Logikfehler in Grenzfällen | Grenzfälle testen, Code lesen |

![Kontextfenster als Stapel: System-Anweisungen, projektspezifische Regeln, Gesprächsverlauf, offene Dateien, ausdrückliche Verweise und Werkzeug-Ausgaben gehen gemeinsam an das Sprachmodell](https://code.visualstudio.com/assets/docs/agents/concepts/context-assembly.png)
_Quelle: VS Code Docs, „Understand context in AI agents“ (https://code.visualstudio.com/docs/agents/concepts/context), Microsoft, CC BY 3.0 US, abgerufen am 07.11.2026._

Was nicht in diesem Stapel steht, existiert für das Modell nicht.

## Agenten-Loop: planen, handeln, prüfen

```mermaid
flowchart LR
    Z["Mensch:<br/>Ziel und Grenzen"] --> P["1 Planen"]
    P --> W["2 Werkzeug nutzen<br/>Datei lesen, ändern,<br/>Befehl ausführen"]
    W --> C["3 Ergebnis prüfen<br/>Ausgabe, Fehler, Tests"]
    C -- "nicht fertig" --> P
    C -- "fertig" --> A["Mensch:<br/>Ergebnis abnehmen"]
```

![Agenten-Loop in der VS-Code-Dokumentation: Prompt, dann Understand, Act und Validate in einer Schleife mit Werkzeugen, am Ende das Ergebnis](https://code.visualstudio.com/assets/docs/agents/concepts/agent-loop.png)
_Quelle: VS Code Docs, „Understand AI agents“ (https://code.visualstudio.com/docs/agents/concepts/agents), Microsoft, CC BY 3.0 US, abgerufen am 07.11.2026._

Ein Bugfix als Beispiel: „Anmeldung scheitert, wenn die E-Mail-Adresse Großbuchstaben enthält.“

1. Der Agent sucht nach `login` und liest die Datei.
2. Er schreibt einen Test mit `Max@Example.com` und führt ihn aus: rot.
3. Er vergleicht die Adresse jetzt in Kleinschreibung und testet erneut: grün.
4. Der Mensch liest die Änderung, denkt an bestehende Konten und übernimmt.

## KI-Code mit zwei typischen Fehlern

```python
# Sieht richtig aus, ist es aber nicht
def is_weekend(day):
    return day.weekday() in (6, 7)
```

`weekday()` liefert 0 (Montag) bis 6 (Sonntag). Die 7 kommt nie vor, der Samstag wird nicht erkannt. Richtig: `in (5, 6)`. Auffallen würde es nur mit einem Test für einen Samstag.

```python
# Funktioniert, ist aber veraltet
from datetime import datetime

created = datetime.utcnow()
```

`utcnow()` ist seit Python 3.12 als veraltet markiert. Aktuell: `datetime.now(timezone.utc)`.

## Entwicklung von 2021 bis 2026

| Stufe | Ab | Wer handelt | Beispiel |
| --- | --- | --- | --- |
| Vorschlag | Juni 2021 | Mensch, KI ergänzt | GitHub Copilot ([GitHub Blog](https://github.blog/news-insights/product-news/introducing-github-copilot-ai-pair-programmer/)) |
| Chat | November 2022 | Mensch kopiert Antworten | ChatGPT, ab 2023 Copilot Chat |
| Agent | Februar 2025 | KI im Loop, Mensch nimmt ab | Copilot Agent Mode ([VS Code Blog](https://code.visualstudio.com/blogs/2025/02/24/introducing-copilot-agent-mode)), Claude Code |

![Ankündigungsbild der GitHub-Copilot-Vorschau von 2021: Editor mit einer JavaScript-Funktion, deren Rumpf Copilot ergänzt hat](https://github.blog/wp-content/uploads/2021/06/GitHub-Copilot_blog-header.png?resize=1600%2C850)
_Quelle: GitHub Blog, „Introducing GitHub Copilot“ (https://github.blog/news-insights/product-news/introducing-github-copilot-ai-pair-programmer/), © GitHub, Pressebild (extern verlinkt), abgerufen am 07.11.2026._

![Chat-Eingabe von Copilot in VS Code mit geöffneter Auswahl Ask, Edit und Agent](https://code.visualstudio.com/assets/updates/1_99/chat-modes.png)
_Quelle: VS Code Release Notes 1.99 (https://code.visualstudio.com/updates/v1_99), Microsoft, CC BY 3.0 US, abgerufen am 07.11.2026._

Oben Stufe 1 (2021), darunter Stufe 3: Im Frühjahr 2025 kommt der Modus „Agent“ in den Chat. Die heutige Oberfläche sieht anders aus.

## Vertiefung: gemeinsame Standards

| Zeit | Ereignis | Bedeutung |
| --- | --- | --- |
| Nov 2024 | Anthropic veröffentlicht MCP ([Anthropic](https://www.anthropic.com/news/model-context-protocol)) | einheitlicher Anschluss für Werkzeuge |
| Aug 2025 | `AGENTS.md` ([agents.md](https://agents.md/)) | eine Regeldatei für viele Agenten |
| Okt 2025 | Agent Skills, `SKILL.md` ([Agent Skills in VS Code](https://code.visualstudio.com/docs/agent-customization/agent-skills)) | Anleitungen nur bei Bedarf laden |
| Dez 2025 | eine Stiftung betreut MCP und `AGENTS.md` ([Linux Foundation](https://www.linuxfoundation.org/press/linux-foundation-announces-the-formation-of-the-agentic-ai-foundation)) | aus Hersteller-Formaten werden Standards |

Für die Recherche heißt das: Eine Anleitung von 2023 beschreibt eine andere Stufe. Das Datum einer Quelle immer prüfen.

## Fazit

- Ein LLM erzeugt wahrscheinlichen Text, keinen geprüften Code.
- Ein Agent arbeitet in der Schleife planen → Werkzeug nutzen → prüfen.
- Ziel, Grenzen und Abnahme liegen beim Menschen.
