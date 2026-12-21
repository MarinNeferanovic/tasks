"""Napišite program vjezba10_zd05.py. Datoteka ulaz5.txt sadrži samo znamenke od 0
do 9, eventualno razmake i prijelaze u novi redak.
• Napišite funkciju broji_znamenke(znamenka, string) koja vraća broj
pojavljivanja zadane znamenke u stringu.
• U izlaz5.txt zapišite frekvenciju svake znamenke koja se pojavljuje: broj
njezinih pojavljivanja podijeljen ukupnim brojem svih znamenaka."""

from pathlib import Path


def broji_znamenke(znamenka, string):
    return string.count(str(znamenka))


with Path(__file__).with_name("ulaz5.txt").open(encoding="utf-8") as ulaz:
    tekst = ulaz.read()

ukupno = sum(broji_znamenke(znamenka, tekst) for znamenka in "0123456789")

with Path(__file__).with_name("izlaz5.txt").open("w", encoding="utf-8") as izlaz:
    for znamenka in "0123456789":
        broj = broji_znamenke(znamenka, tekst)
        if broj > 0:
            izlaz.write(f"{znamenka}: {broj / ukupno}\n")

