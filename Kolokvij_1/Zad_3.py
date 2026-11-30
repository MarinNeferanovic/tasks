"""Napišite program kolokvij1_zd03.py koji učitava niz znakova (string) i jedan znak. Program ispisuje koliko
se puta uneseni znak pojavljuje u stringu. Velika i mala slova smatraju se različitim znakovima.
Primjer. Za unos „Ananas” i znak a program ispisuje 2."""

a = input("Unesite niz znakova: ")
z = input("Unesite znak koji želite naći unutar niza: ")
count = 0
r=set()
r.add(a)
for i in str(r):
    if z in a:
        count = count + 1
print(count)

