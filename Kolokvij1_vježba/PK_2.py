"""Napišite program kolokvij1_zd02.py i definirajte funkciju cijena_dostave(masa, vrijednost_narudzbe).
Funkcija prima masu paketa u gramima i vrijednost narudžbe u eurima te vraća konačnu cijenu dostave u
eurima. Oba su argumenta pozitivni cijeli brojevi.
Masa paketa Osnovna cijena dostave
Do uključivo 1000 g 3 €
Od 1001 do uključivo 5000 g 5 €
Više od 5000 g 8 €
Ako je vrijednost narudžbe najmanje 50 €, a masa paketa najviše 5000 g, dostava je besplatna. U glavnom
dijelu programa učitajte oba podatka, pozovite funkciju i ispišite cijenu koju ona vrati."""


masa = int(input("Unesite masu paketa u gramima: "))
vrijednost_narudzbe = float(input("Unesite vrijednost narudžbe u eurima: "))
def cijena_dostave(masa, vrijednost_narudzbe):
    if vrijednost_narudzbe >= 50 and masa <= 5000:
        return 0
    elif masa <= 1000:
        return 3
    elif masa <= 5000:
        return 5
    elif masa > 5000:
        return 8

print(cijena_dostave(masa, vrijednost_narudzbe))