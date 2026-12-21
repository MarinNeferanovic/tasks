"""Napišite program vjezba10_zd08.py koji koristi funkcije za kompresiju i
dekompresiju teksta napisane na prethodnim vježbama.
• Omogućite korisniku odabir kompresije ili dekompresije.
• Učitajte naziv ulazne datoteke i naziv izlazne datoteke.
• Čitajte ulaznu datoteku redak po redak, primijenite odabranu funkciju na svaki
redak i dobiveni tekst spremite u izlaznu datoteku.
Isprobajte kompresiju, a zatim dekompresiju dobivene datoteke. Provjerite
odgovara li sadržaj izvornome tekstu."""

from itertools import groupby
from pathlib import Path


def kompresija(tekst):
    """Svaki niz istih znakova zapisuje kao broj:znak (npr. aaabb -> 3:a2:b)."""
    return "".join(f"{sum(1 for _ in grupa)}:{znak}"
                   for znak, grupa in groupby(tekst))


def dekompresija(tekst):
    rezultat = []
    i = 0
    while i < len(tekst):
        kraj = tekst.find(":", i)
        if kraj == -1 or not tekst[i:kraj].isascii() or not tekst[i:kraj].isdigit():
            raise ValueError("Neispravan komprimirani zapis.")
        broj = int(tekst[i:kraj])
        if broj < 1 or kraj + 1 >= len(tekst):
            raise ValueError("Neispravan komprimirani zapis.")
        rezultat.append(tekst[kraj + 1] * broj)
        i = kraj + 2
    return "".join(rezultat)


def main():
    odabir = input("Odaberite 1 za kompresiju ili 2 za dekompresiju: ").strip()
    if odabir not in ("1", "2"):
        print("Neispravan odabir.")
        return

    naziv_ulaza = input("Naziv ulazne datoteke: ").strip()
    naziv_izlaza = input("Naziv izlazne datoteke: ").strip()
    ulazna = Path(__file__).parent / naziv_ulaza
    izlazna = Path(__file__).parent / naziv_izlaza
    if ulazna.resolve() == izlazna.resolve():
        print("Ulazna i izlazna datoteka moraju biti različite.")
        return

    funkcija = kompresija if odabir == "1" else dekompresija
    with ulazna.open(encoding="utf-8", newline="") as ulaz:
        with izlazna.open("w", encoding="utf-8", newline="") as izlaz:
            for redak in ulaz:
                # Prijelazi redaka ostaju izvan komprimiranog zapisa.
                tekst = redak.removesuffix("\n")
                novi_redak = "\n" if redak.endswith("\n") else ""
                izlaz.write(funkcija(tekst) + novi_redak)
    print("Datoteka je spremljena.")


if __name__ == "__main__":
    main()

