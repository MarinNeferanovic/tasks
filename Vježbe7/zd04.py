"""Zamislite da vam vremenski API daje jedno mjerenje temperature dnevno za
Zadar. Podatke za ovu vježbu simulirajte pomoću modula random, koji
učitavate naredbom from random import *.
1. Generirajte 90 slučajnih cijelih brojeva od −5 do 30 i spremite ih u
listu. Svaki broj predstavlja temperaturu jednog dana u Celzijevim
stupnjevima. Prvi broj predstavlja najstarije mjerenje, a posljednji
jučerašnje.
2. Iz liste odredite i ispišite najvišu i najnižu temperaturu.
3. Izračunajte prosječnu temperaturu svih 90 dana i ispišite je na jednu
decimalu."""

from random import *

temperatures = []
for i in range(90):
    temperatures.append(randint(-5, 30))

print("Najviša temperatura:", max(temperatures))
print("Najniža temperatura:", min(temperatures))
print("Lista temperature:", temperatures)

average = sum(temperatures) / len(temperatures)
print("Prosjek temperature:", round(average, 1))
