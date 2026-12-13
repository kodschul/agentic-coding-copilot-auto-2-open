# FAQ

## Copilot

**Geht der Kurs mit IntelliJ oder PyCharm?**

- Ja, fast vollständig
- Hooks gibt es dort noch nicht, Modul 8 braucht VS Code
- → [Lab 2.1](../m02-copilot-essentials/l01-project-setup.md)

**Warum fehlen `/explain` und `/fix` im Chat?**

- Gehören zum Local-Harness, der ausläuft
- Im Copilot-Harness die Frage normal stellen
- → [Lab 2.3](../m02-copilot-essentials/l03-chat-modes.md)

**Warum bleibt Autopilot aus?**

- Er erteilt Freigaben selbst
- Erst sinnvoll mit Regeln, Tests und Gate

## Bausteine

**`AGENTS.md` oder `copilot-instructions.md`?**

- In VS Code wirken beide, nur eine pflegen
- JetBrains liest `copilot-instructions.md`
- → [Lab 4.1](../m04-instructions/l01-project-instructions.md)

**Instruction, Skill oder Agent?**

- Instruction: gilt immer
- Skill: Ablauf bei Bedarf
- Agent: Rolle mit Rechten

**Skill oder Agent wird nicht gefunden?**

- Neue Sitzung öffnen
- Skill: Ordnername gleich `name`, Datei `SKILL.md`
- Agent: Datei endet auf `.agent.md`

**Funktioniert das auch mit Java und C#?**

- Ja, nur die Befehle in den Dateien ändern sich
- → [Lab 11.1](../m11-wrap-up/l01-recap.md)

## Sicherheit

**Reicht ein Scanner?**

- Nein, er findet nur bekannte Muster
- Skill und Review finden den Rest
- → [Lab 6.1](../m06-security-gates/l01-scanners.md)

**Schützt ein Hook vollständig?**

- Nein, er prüft nur, was im Skript steht
- Freigaben bleiben an

**Was tun, wenn ein Secret im Chat gelandet ist?**

- Als bekannt behandeln und sofort erneuern

## Projekt

**Übung verpasst?**

```bash
python3 project/focuslist/catch_up.py mNN $HOME/kurs/focuslist-mNN
```

- `mNN` ist das Modul, mit dem es weitergeht
- Danach „Start“ in der `README.md` des neuen Ordners

**Port 5000 belegt?**

- `--port 5001` an den Startbefehl hängen

**Passwort des Admins vergessen?**

- `data/users.json` löschen (entfernt alle Konten) und den Admin neu anlegen

**Ergebnis sieht anders aus als im Handout?**

- Normal, KI-Antworten schwanken
- Der Checkpoint zählt, nicht der Wortlaut
