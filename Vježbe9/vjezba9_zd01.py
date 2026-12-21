"""Napišite program vjezba9_zd01.py. Učitajte šest cijelih brojeva i spremite ih u dva
retka po tri broja. Ispišite svaki redak zasebno. Zatim ispišite broj u drugom retku i
trećem stupcu."""


brojevi = [int(broj) for broj in input().split()]

while len(brojevi) < 6:
    brojevi.extend(int(broj) for broj in input().split())

matrica = [brojevi[:3], brojevi[3:6]]

for redak in matrica:
    print(*redak)

print(matrica[1][2])

