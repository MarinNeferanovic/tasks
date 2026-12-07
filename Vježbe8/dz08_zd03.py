"""Napišite program dz08_zd03.py koji od korisnika traži unos šest iznosa potrošenih na prijevoz
tijekom mjeseca. Iznose u eurima spremite u jednu listu.
• Napišite funkciju ukupan_trosak(troskovi) koja prima listu iznosa i vraća njihov zbroj.
• Napišite funkciju troskovi_iznad_praga(troskovi, prag) koja vraća novu listu s iznosima
strogo većima od praga. Zadržite njihov redoslijed.
• U glavnom programu ispišite ukupan trošak na dvije decimale. Zatim zatražite unos praga
te ispišite listu iznosa većih od praga i njihov broj."""


def ukupan_trosak(troskovi):
    return sum(troskovi)

def troskovi_iznad_praga(troskovi, prag):
    return [t for t in troskovi if t > prag]

troskovi = []
for i in range(6):
    iznos = float(input(f"Unesi {i + 1}. iznos u eurima: "))
    troskovi.append(iznos)

print(f"Ukupan trošak: {ukupan_trosak(troskovi):.2f} EUR")

prag = float(input("Unesi prag: "))
iznad_praga = troskovi_iznad_praga(troskovi, prag)

print("Iznosi veći od praga:", iznad_praga)
print("Njihov broj:", len(iznad_praga))