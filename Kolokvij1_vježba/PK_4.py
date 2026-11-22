"""Napišite program kolokvij1_zd04.py koji učitava dva prirodna broja. Brojeve možete unijeti bilo kojim
redoslijedom. Ispišite sve brojeve koji su strogo između unesenih brojeva i čiji je zbroj znamenaka jednak
10. Ispišite ih od najmanjeg prema najvećem, svaki u zasebnom retku."""

a = int(input("Unesite prvi prirodni broj: "))
b = int(input("Unesite drugi prirodni broj: "))

if a > b:
    a, b = b, a

for i in range(a + 1, b):
    if sum(int(d) for d in str(i)) == 10:
        print(i)
