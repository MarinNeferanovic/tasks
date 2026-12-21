"""Napišite program vjezba9_zd03.py. Učitajte redni broj retka i sjedala. Korisnik
broji retke i sjedala od 1. Spremite obje vrijednosti u n-torku, ispišite je i
raspakirajte. Ispišite redak i sjedalo u jednoj rečenici."""

redak = int(input("Unesite redni broj retka: "))
sjedalo = int(input("Unesite redni broj sjedala: "))

rezervacija = (redak, sjedalo)
print(rezervacija)

redak, sjedalo = rezervacija
print(f"Vaše sjedalo je u {redak}. retku, na {sjedalo}. mjestu.")

