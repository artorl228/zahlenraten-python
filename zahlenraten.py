import random

print("=== Zahlenraten ===")
print("Ich denke an eine Zahl zwischen 1 und 100.")

geheime_zahl = random.randint(1, 100)
versuche = 0

while True:
    eingabe = input("Dein Tipp: ")

    if not eingabe.isdigit():
        print("Bitte gib eine Zahl ein.")
        continue

    tipp = int(eingabe)
    versuche = versuche + 1

    if tipp < geheime_zahl:
        print("Zu klein!")
    elif tipp > geheime_zahl:
        print("Zu groß!")
    else:
        print(f"Richtig! Du hast {versuche} Versuche gebraucht.")
        break
