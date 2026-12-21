"""Napišite program vjezba10_zd04.py koji iz ulaz4.txt čita izraze oblika broj operacija
broj, svaki u zasebnom retku. Izračunajte rezultat operacije (+, -, * ili /) te ga
zapišite u izlaz4.txt, svaki rezultat u poseban redak."""

from pathlib import Path


with Path(__file__).with_name("ulaz4.txt").open(encoding="utf-8") as ulaz:
    with Path(__file__).with_name("izlaz4.txt").open("w", encoding="utf-8") as izlaz:
        for redak in ulaz:
            if not redak.strip():
                continue

            prvi, operacija, drugi = redak.split()
            a = float(prvi)
            b = float(drugi)

            if operacija == "+":
                rezultat = a + b
            elif operacija == "-":
                rezultat = a - b
            elif operacija == "*":
                rezultat = a * b
            elif operacija == "/":
                rezultat = a / b
            else:
                raise ValueError(f"Nepoznata operacija: {operacija}")

            izlaz.write(f"{rezultat}\n")
