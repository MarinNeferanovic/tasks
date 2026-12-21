"""Napišite program vjezba10_zd03.py koji sve retke iz ulaz3.txt prepisuje u izlaz3.txt
tako da svaki redak prethodno numerira."""

from pathlib import Path


with Path(__file__).with_name("Ulaz3.txt").open(encoding="utf-8") as ulaz:
    with Path(__file__).with_name("Izlaz3.txt").open("w", encoding="utf-8") as izlaz:
        for broj, redak in enumerate(ulaz, start=1):
            izlaz.write(f"{broj}. {redak}")