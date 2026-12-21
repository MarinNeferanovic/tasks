"""Napišite program vjezba9_zd04.py. Zadajte listu od četiri n-torke oblika (ime,
bodovi). Ispišite ime i bodove svakoga tko ima najmanje 8 bodova. Ispišite koliko ih
je prešlo ili dosegnulo prag te prosjek bodova svih sudionika na jednu decimalu."""

sudionici = [("Ana", 10), ("Marko", 7), ("Iva", 8), ("Luka", 5)]
broj_prolaznika = 0
ukupno_bodova = 0

for ime, bodovi in sudionici:
    ukupno_bodova += bodovi
    if bodovi >= 8:
        print(f"{ime}: {bodovi}")
        broj_prolaznika += 1

prosjek = ukupno_bodova / len(sudionici)
print(f"Broj sudionika s najmanje 8 bodova: {broj_prolaznika}")
print(f"Prosjek bodova svih sudionika: {prosjek:.1f}")

