"""Napišite program vjezba10_zd01.py koji od svih znakova u datoteci ulaz1.txt
ispisuje samo slova. Za sadržaj "Bolje 1, nego 0!" program treba ispisati
"Boljenego"."""

from pathlib import Path


with open(Path(__file__).with_name("ulaz1.txt"), encoding="utf-8") as datoteka:
    for znak in datoteka.read():
        if znak.isalpha():
            print(znak, end="")

print()
