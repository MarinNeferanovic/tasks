"""Napišite program dz08_zd01.py koji od korisnika traži unos broja koraka za svaki dan u
tjednu, od ponedjeljka do nedjelje. Unesene vrijednosti spremite u listu.
• Ispišite redni broj svakog dana u kojem je korisnik napravio najmanje 8 000 koraka.
Ponedjeljak je dan 1.
• Ispišite koliko je dana korisnik ostvario cilj.
• Izračunajte i ispišite koliko je koraka ukupno nedostajalo do dnevnog cilja. Primjerice, ako
je korisnik jedan dan napravio 7 500 koraka, taj dan ukupnom manjku pridonosi 500
koraka."""

koraci = []
for i in range(7):
    koraci.append(int(input(f"Unesite broj koraka za dan {i + 1}: ")))

print("Dani u kojima je korisnik napravio najmanje 8 000 koraka:")
for i, k in enumerate(koraci, start=1):
    if k < 8000:
        print(f"Dan {i}: {k} koraka")

print()
cilj = 0
for k in koraci:
    if k >= 8000:
        cilj += 1

print(f"Korisnik je ostvario cilj u {cilj} dana.")

manjak = 0
for k in koraci:
    if k < 8000:
        manjak += 8000 - k

print(f"Ukupno nedostajalo je {manjak} koraka do dnevnog cilja.")
