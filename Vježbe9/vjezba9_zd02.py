"""Napišite program vjezba9_zd02.py. Zadajte tablicu s tri retka i četiri stupca. U istoj
tablici zamijenite svaki negativan broj nulom. Ispišite retke prije i poslije promjene
te broj zamjena."""

tablica = [[3, -2, 0, 5], [-1, 7, -4, 2], [6, -3, 8, -5]]

print("Prije promjene:")
for redak in tablica:
    print(*redak)

broj_zamjena = 0
for i in range(len(tablica)):
    for j in range(len(tablica[i])):
        if tablica[i][j] < 0:
            tablica[i][j] = 0
            broj_zamjena += 1

print("Poslije promjene:")
for redak in tablica:
    print(*redak)

print(f"Broj zamjena: {broj_zamjena}")

