"""Napišite program kolokvij1_zd01.py koji učitava cijeli broj različit od nule. Ispišite sve njegove negativne i
pozitivne djelitelje koji su parni i djeljivi i s 2 i sa 5. Djelitelje ispišite od najmanjeg prema najvećem, svaki u
zasebnom retku. Ako takvih djelitelja nema, ispišite „Nema takvih djelitelja.”"""

broj = int(input("Unesite cijeli broj: "))

if broj == 0:
    print("Uneseni broj je nula.")
else:
    pronađen = False

    for kandidat in range(-abs(broj), abs(broj) + 1):
        if kandidat == 0:
            continue

        if (
            broj % kandidat == 0
            and kandidat % 2 == 0
            and kandidat % 5 == 0
        ):
            print(kandidat)
            pronađen = True

    if not pronađen:
        print("Nema takvih djelitelja.")