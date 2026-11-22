"""Napišite program kolokvij1_zd03.py koji učitava niz znakova (string) i ispisuje broj različitih znakova u
njemu. Računaju se i razmaci i interpunkcijski znakovi."""

a = input("Unesite niz znakova: ")

r_z = set()
for znak in a:
    if znak in "0123456789":
        r_z.add(znak)

print(len(r_z))