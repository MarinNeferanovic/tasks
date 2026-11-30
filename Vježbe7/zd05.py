"""Trgovina prati zalihe 20 proizvoda. Pomoću modula random generirajte 20
slučajnih cijelih brojeva od 0 do 30 i spremite ih u listu. Svaki broj
predstavlja količinu jednog proizvoda na zalihi.
1. Ispišite početnu listu i prebrojite koliko je proizvoda rasprodano.
Rasprodani proizvodi imaju zalihu 0.2. U postojećoj listi povećajte zalihu svakog proizvoda koji ima manje od
5 komada za 10 komada. U nadopunu uključite i rasprodane
proizvode.
3. Ispišite listu nakon nadopune i ukupan broj dodanih komada."""

from random import *

zalihe = []
for i in range(20):
    zalihe.append(randint(0, 30))

print("Početna lista zaliha:", zalihe)

rasprodano = 0
for zaliha in zalihe:
    if zaliha == 0:
        rasprodano += 1

print("Broj rasprodanih proizvoda:", rasprodano)

dodano = 0
for i in range(len(zalihe)):
    if zalihe[i] < 5:
        zalihe[i] += 10
        dodano += 10

print("Lista zaliha nakon nadopune:", zalihe)
print("Ukupan broj dodanih komada:", dodano)
