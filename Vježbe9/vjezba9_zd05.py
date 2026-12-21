"""Napišite program vjezba9_zd05.py. Zadajte rječnik s količinama triju proizvoda.
Učitajte naziv proizvoda i nenegativan broj komada koje treba dodati. Ako
proizvoda nema, dodajte ga u rječnik. Ispišite sve proizvode i njihove količine, svaki
u svojem retku."""


zalihe = {"kruh": 6, "mlijeko": 4, "jaja": 12}
proizvod = input("Unesite naziv proizvoda: ").strip().lower()
komada = int(input("Koliko komada dodajete? "))
if proizvod in zalihe:
        zalihe[proizvod] += komada
else:
    zalihe[proizvod] = komada
    print(f"Dodano {komada} komada proizvoda {proizvod}.")
for naziv, kolicina in zalihe.items():
    print(f"{naziv}: {kolicina}")