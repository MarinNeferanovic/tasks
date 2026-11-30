"""Napišite program kolokvij1_zd02.py i definirajte funkciju cijena_najma(trajanje, broj_bodova). Funkcija
prima trajanje najma u minutama i broj bodova na članskoj kartici te vraća konačnu cijenu najma u
eurima. Oba su argumenta pozitivni cijeli brojevi."""

trajanje = int(input("Unesite trajanje u minutama: "))
broj_bodova = int(input("Unesite bodove na kartici: "))
def cijena_najma(trajanje, broj_bodova):
    if broj_bodova >= 100 and trajanje <= 120:
        return 0
    elif trajanje <= 30:
        return 3
    elif trajanje <= 120:
        return 6
    elif trajanje > 120:
        return 10

print(cijena_najma(trajanje, broj_bodova),"€")