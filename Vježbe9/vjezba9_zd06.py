"""Napišite program vjezba9_zd06.py. Zadajte listu n-torki oblika (proizvod, količina)
u kojoj se barem jedan proizvod pojavljuje više puta. U rječnik spremite ukupnu
količinu za svaki proizvod. Ispišite naziv i ukupnu količinu svakog proizvoda te
zbroj svih naručenih komada."""

narudzbe = [("kruh", 2), ("mlijeko", 1), ("jaja", 6), ("kruh", 3), ("mlijeko", 2)]
zalihe = {}
for proizvod, kolicina in narudzbe:
    if proizvod in zalihe:
        zalihe[proizvod] += kolicina
    else:
        zalihe[proizvod] = kolicina

for naziv, kolicina in zalihe.items():
    print(f"{naziv}: {kolicina}")

print(f"Ukupno naručenih komada: {sum(zalihe.values())}")