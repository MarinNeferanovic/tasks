"""Napišite program kolokvij1_zd04.py koji implementira igru pogađanja brojeva. Program nasumično
odabire cijeli broj između 1 i 100, a korisnik ima neograničen broj pokušaja da pogodi taj broj.
Nakon svakog unosa, program treba korisniku dati povratnu informaciju o tome je li uneseni broj:
Manji ili veći
Program završava kada korisnik pogodi točan broj, a tada se ispisuje broj pokušaja koje je korisnik trebao
da bi došao do rješenja."""

from random import random

#while True:
for i in range(3):
    a = int(random()) 
    b = int(input("Probajte pogoditi broj od 1 do 100: "))
    if a == b:
        print("Pogodili ste!")
        break
    else:
        print("Niste pogodili, pokušajte ponovno")
        print(a)
