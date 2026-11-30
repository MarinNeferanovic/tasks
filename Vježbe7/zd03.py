"""Napišite program vjezba7_zd03.py koji od korisnika traži unos dvaju
prirodnih brojeva m i n, oba veća od nule.
Program treba ispisati njihov najmanji zajednički višekratnik, odnosno
najmanji pozitivan cijeli broj djeljiv i s m i s n."""

m = int(input("Unesite prvi prirodni broj: "))
n = int(input("Unesite drugi prirodni broj: "))

if m > 0 and n > 0:
    def lcm(a, b):
        if a > b:
            greater = a
        else:
            greater = b

        while True:
            if greater % a == 0 and greater % b == 0:
                lcm = greater
                break
            greater += 1

        return lcm

    print("Najmanji zajednički višekratnik brojeva", m, "i", n, "je:", lcm(m, n))