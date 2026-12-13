# Cheatsheet Modul 3: Prompt-Engineering und Vibecoding

Stand: 12/2026

## Prompt-Bauplan

| Teil | Inhalt |
| --- | --- |
| Ziel | ein Satz: Was soll entstehen? |
| Kontext | Dateien, Feldnamen, echte Beispielantwort |
| Vorgaben | Regeln und Grenzen, z. B. „keine neuen Pakete“ |
| Fertig, wenn | beobachtbares Ergebnis, Tests |

Kopiervorlage:

```text
Ziel: …
Kontext: …
Vorgaben: …
Fertig, wenn: …
```

## Sicherer Prompt

| Nie | Stattdessen |
| --- | --- |
| Passwort, Schlüssel, Token | Platzhalter `<API_KEY>` |
| echte Kundendaten | erfundene Beispiele |
| „mach, was nötig ist“ | Grenzen nennen |

## Vibecoding oder agentisch

| Frage | Ja → |
| --- | --- |
| Lebt der Code länger als ein paar Tage? | agentisch |
| Arbeiten andere mit? | agentisch |
| Echte Nutzerdaten oder Internet? | agentisch |
| Kostet ein Fehler Geld oder Vertrauen? | agentisch |
| viermal Nein | Vibecoding ist in Ordnung |

## API ansprechen

| Befehl | Wirkung |
| --- | --- |
| `curl "http://127.0.0.1:5000/api/tasks?status=open"` | Antwort der API anzeigen (Windows: `curl.exe`) |
| `python tools/client.py` | eigener Client, zeigt offene Aufgaben |

## Schnellprüfung für KI-Code

| Prüfung | Mangel |
| --- | --- |
| leeren Titel absenden | fehlende Validierung |
| `<b>fett</b>` als Titel | fehlendes Escaping |
| unbekannte Nummer aufrufen | stiller Fehler statt 404 |
| im Code nach `\|safe` und festen Schlüsseln suchen | Sicherheitslücke |
| Anzahl der Tests vorher und nachher | neue Funktion ohne Test |
