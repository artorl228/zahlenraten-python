# Zahlenraten

Ein kleines Spiel für das Terminal, geschrieben in Python.
Der Computer denkt sich eine Zahl zwischen 1 und 100 aus und ich muss sie erraten.
Nach jedem Tipp bekomme ich einen Hinweis: "Zu klein" oder "Zu groß".

Das war eines meiner ersten Python-Projekte.

## Starten

Python 3 muss installiert sein.

```bash
python zahlenraten.py
```

## Beispiel

```
=== Zahlenraten ===
Ich denke an eine Zahl zwischen 1 und 100.
Dein Tipp: 50
Zu klein!
Dein Tipp: 75
Zu groß!
Dein Tipp: 63
Richtig! Du hast 3 Versuche gebraucht.
```

## Was ich dabei gelernt habe

- Variablen und Zufallszahlen (`random`)
- Eingaben mit `input()` lesen
- Schleifen (`while`) und Bedingungen (`if`, `elif`, `else`)
- Eingaben prüfen, damit das Programm nicht abstürzt

## Ideen für später

- Anzahl der Versuche begrenzen
- Schwierigkeitsstufen (z. B. 1 bis 10 oder 1 bis 1000)
- Nach dem Spiel fragen, ob man noch einmal spielen möchte
