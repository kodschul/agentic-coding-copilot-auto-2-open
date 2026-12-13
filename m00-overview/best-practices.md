# Best Practices

## Aufträge an den Agenten

| Regel | Warum |
| --- | --- |
| Ziel, Kontext, Vorgaben, „fertig wenn“ nennen | weniger Raten |
| erst Plan, dann Agent | Annahmen fallen vor dem Code auf |
| ein Feature pro Auftrag | kleine Änderungen lassen sich prüfen |
| echte Beispieldaten anhängen, keine Kundendaten | passt, ohne etwas zu verraten |

## Kontrolle behalten

| Regel | Warum |
| --- | --- |
| jeden Befehl vor der Freigabe lesen | teure Fehler passieren im Terminal |
| jeden Diff lesen, dann Keep oder Undo | Unbestelltes fällt auf |
| keine Secrets im Chat | gesendet ist gesendet |
| nach neuen Regeln eine neue Sitzung öffnen | alte Sitzungen kennen sie nicht |

## Bausteine

| Regel | Warum |
| --- | --- |
| `AGENTS.md` höchstens 40 Zeilen | jede Zeile kostet Kontext |
| Regeln in Instructions, Abläufe in Skills | Skills laden nur bei Bedarf |
| Prüfer darf nur lesen | keine Reparatur am eigenen Befund vorbei |
| harte Verbote als Hook | Bitten werden übersehen |
| nur geprüfte MCP-Server | laufen mit den eigenen Rechten |
| Spec für große Features | Missverständnisse sind noch billig |

## Qualität und Auslieferung

| Regel | Warum |
| --- | --- |
| Normalfall, Grenzfall, Fehlerfall testen | Fehler sitzen am Rand |
| erst messen, dann beschleunigen | Vermutungen treffen oft daneben |
| ein Gate für Hook, Release und Pipeline | überall dieselben Regeln |
| Auslieferung nur mit Freigabe | ein Mensch entscheidet |
| Metriken im Verlauf lesen | einzelne Werte täuschen |
