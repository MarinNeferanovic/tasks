"""Napišite program vjezba4_zd03.py. Definirajte funkcije zbroj(a, b), razlika(a, b), umnozak(a, b) i
kvocijent(a, b). Svaka funkcija vraća rezultat svoje računske operacije.
U glavnom programu učitajte dva cijela broja i znak operacije (+, -, * ili /). Pozovite odgovarajuću funkciju i
ispišite rezultat. Ako je znak operacije neispravan ili korisnik pokuša podijeliti nulom, ispišite odgovarajuću
poruku o pogrešci i završite program.
Primjer. Za brojeve 12 i 5 te operaciju - program ispisuje 7."""

a = int(input("Unesite cijeli broj a: "))
b = int(input("Unesite cijeli broj b: "))
z = input("Unesite znak +,-,* ili / : ")

if z == "+":
    def zbroj(a,b):
        return a+b
    print(a+b)
elif z == "-":
    def razlika(a,b):
        return a-b
    print(a-b)
elif z == "*":
    def umnožak(a,b):
        return a*b
    print(a*b)
elif z == "/":
    def kvocijent(a,b):
        return a/b
    print(a/b)
else:
    print("Niste unijeli dobar znak ili cijeli broj")