"""Napišite program dz09_zd02.py. Zadajte listu od pet n-torki oblika (naziv, cijena).
Cijene su nenegativni iznosi u eurima.
• Za svaki artikl čija je cijena najmanje 20 € izračunajte novu cijenu uz popust od
10 %.
• U novu listu spremite n-torke (naziv, nova_cijena) samo za artikle s popustom.
Zadržite početni redoslijed.
• Ispišite naziv i novu cijenu svakog artikla s popustom. Cijenu prikažite na dvije
decimale. Ispišite i broj artikala s popustom."""

artikli = [("Majica", 15), ("Hlače", 40), ("Kapa", 10), ("Ruksak", 20), ("Tenisice", 65)]
artikli_s_popustom = []

for naziv, cijena in artikli:
    if cijena >= 20:
        nova_cijena = cijena * 0.9
        artikli_s_popustom.append((naziv, nova_cijena))

for naziv, nova_cijena in artikli_s_popustom:
    print(f"{naziv}: {nova_cijena:.2f} €")

print(f"Broj artikala s popustom: {len(artikli_s_popustom)}")

