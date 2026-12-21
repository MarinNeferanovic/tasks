"""Napišite program vjezba10_zd07.py koji u ulaz7.txt pronalazi cijele brojeve.
Zanemarite vodeće nule i sortirajte brojeve uzlazno. Zapišite ih u izlaz7.txt,
odvojene zarezom.
Primjer ulaza: Ovo su neki brojevi: 15 192 002 928.3 K005.
Očekivani izlaz: 2, 5, 15, 192, 928
Prema zadanom primjeru, iz decimalnog zapisa 928.3 uzima se cijeli dio 928, a 3 se
ne izdvaja zasebno. Vodeće nule ne mijenjaju vrijednost broja."""

from pathlib import Path
import re

with Path(__file__).with_name("ulaz7.txt").open(encoding="utf-8") as ulaz:
    with Path(__file__).with_name("izlaz7.txt").open("w", encoding="utf-8") as izlaz:
        tekst = ulaz.read()
        brojevi = re.findall(r'[0-9]+(?:\.[0-9]+)?', tekst)
        brojevi = [int(broj.split(".")[0]) for broj in brojevi]
        brojevi.sort()
        izlaz.write(", ".join(str(broj) for broj in brojevi))
