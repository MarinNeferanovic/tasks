"""Napišite program dz09_zd01.py. Simulirajte broj posjetitelja tijekom triju dana. Za
svaki dan generirajte četiri slučajna cijela broja od 0 do 30 pomoću randint(0, 30).
• Spremite podatke u dvodimenzionalnu listu s tri retka. Jedan redak predstavlja
jedan dan, a jedan stupac jedan termin.
• Ispišite svaki redak i ukupan broj posjetitelja toga dana.
• Ispišite redni broj dana s najviše posjetitelja i njegov ukupan broj posjetitelja.
Dani se broje od 1. Ako više dana ima isti najveći zbroj, ispišite prvi takav dan."""

from random import randint


posjetitelji = [[randint(0, 30) for termin in range(4)] for dan in range(3)]
ukupno_po_danu = []

for dan, redak in enumerate(posjetitelji, start=1):
    ukupno = sum(redak)
    ukupno_po_danu.append(ukupno)
    print(f"Dan {dan}: {redak}, ukupno posjetitelja: {ukupno}")

najvise = max(ukupno_po_danu)
najbolji_dan = ukupno_po_danu.index(najvise) + 1
print(f"Najviše posjetitelja bilo je {najbolji_dan}. dana: {najvise}")

