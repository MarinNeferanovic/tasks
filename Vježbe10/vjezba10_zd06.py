"""Napišite program vjezba10_zd06.py koji iz ulaz6.txt čita ime, masu u kg i visinu u
metrima. Izračunajte indeks tjelesne mase kao masu podijeljenu kvadratom visine.
U izlaz6.txt ispišite imena i indekse sortirane silazno prema indeksu, na dvije
decimale."""

from pathlib import Path

with Path(__file__).with_name("ulaz6.txt").open(encoding="utf-8") as ulaz:
    with Path(__file__).with_name("izlaz6.txt").open("w", encoding="utf-8") as izlaz:
        podaci = []
        for redak in ulaz:
            if not redak.strip():
                continue

            ime, masa, visina = redak.split()
            masa = float(masa)
            visina = float(visina)

            imt = masa / (visina ** 2)
            podaci.append((ime, imt))

        podaci.sort(key=lambda x: x[1], reverse=True)

        for ime, imt in podaci:
            izlaz.write(f"{ime}: {imt:.2f}\n")