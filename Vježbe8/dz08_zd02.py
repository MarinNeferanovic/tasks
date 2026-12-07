"""Napišite program dz08_zd02.py koji simulira broj putnika koji čekaju autobus na 12 stajališta.
Pomoću modula random generirajte 12 cijelih brojeva od 0 do 25 i spremite ih u listu.
• Ispišite početnu listu.
• Na svakom stajalištu autobus pokupi do 10 putnika. U istoj listi na svakom indeksu upišite
koliko ih je ostalo čekati. Ako je čekalo 14 putnika, upišite 4. Ako ih je čekalo 6, upišite 0.
• Ispišite izmijenjenu listu i ukupan broj putnika koji čekaju drugu vožnju."""

from random import randint

stajalista = [randint(0, 25) for _ in range(12)]
print("Početna lista:", stajalista)

for i in range(12):
    if stajalista[i] > 10:
        stajalista[i] -= 10
    else:
        stajalista[i] = 0

print("Izmijenjena lista:", stajalista)
print("Ukupan broj putnika koji čekaju drugu vožnju:", sum(stajalista))