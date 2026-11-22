"""Napišite program kolokvij1_zd05.py koji učitava dnevni limit potrošnje vode u litrama, a zatim učitava
potrošnju za svaki od sedam dana. Limit i dnevne potrošnje zadaju se kao nenegativni cijeli brojevi.
Ispišite broj dana u kojima je potrošnja bila veća od limita i ukupan broj litara potrošenih iznad limita. Za
svaki dan s prekoračenjem u ukupni zbroj dodajte samo razliku između potrošnje i limita."""


limit_vode = int(input("Unesite dnevni limit potrošnje vode: "))
potrošnja = []

for dan in range(1, 8):
    dnevna_potrošnja = int(input(f"Unesite potrošnju za {dan}. dan: "))
    potrošnja.append(dnevna_potrošnja)


def izračunaj_prekoračenje(limit, dnevne_potrošnje):
    prekoračenje = 0
    ukupno_prekoračenje = 0

    for dnevna_potrošnja in dnevne_potrošnje:
        if dnevna_potrošnja > limit:
            prekoračenje += 1
            ukupno_prekoračenje += dnevna_potrošnja - limit

    return prekoračenje, ukupno_prekoračenje


prekoračenje, ukupno_prekoračenje = izračunaj_prekoračenje(
    limit_vode,
    potrošnja,
)

print(f"Broj dana s prekoračenjem: {prekoračenje}")
print(f"Ukupan broj litara potrošenih iznad limita: {ukupno_prekoračenje}")