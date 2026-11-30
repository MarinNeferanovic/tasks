"""Kafić planira akciju u kojoj se na svaki račun od najmanje 20 € odobrava 10
% popusta. Pomoću modula random generirajte 30 slučajnih cijelih iznosa
od 5 do 40 € i spremite ih u listu.
1. Napravite novu listu s konačnim iznosima svih računa. Zadržite
redoslijed iz početne liste.
2. Prebrojite i ispišite koliko je računa dobilo popust.
3. Ispišite ukupan iznos svih računa prije i nakon primjene popusta. Oba
iznosa prikažite na dvije decimale."""

from random import *

racuni = []
for i in range(30):
    racuni.append(randint(5, 40))

print("Početna lista računa:", racuni)

krajnji_racuni = []
popust = 0
for racun in racuni:
    if racun >= 20:
        krajnji_racuni.append(racun * 0.9)
        popust += 1
    else:
        krajnji_racuni.append(racun)

print("Lista konačnih računa:", krajnji_racuni)
print("Broj računa s popustom:", popust)

ukupan_iznos_prije = sum(racuni)
ukupan_iznos_nakon = sum(krajnji_racuni)

print("Ukupan iznos prije popusta:", round(ukupan_iznos_prije, 2))
print("Ukupan iznos nakon popusta:", round(ukupan_iznos_nakon, 2))