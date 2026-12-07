"""Napišite program dz08_zd04.py koji simulira rezervacije za 10 termina na sportskom igralištu.
Pomoću modula random popunite listu nulama i jedinicama. Vrijednost 0 označava slobodan
termin, a 1 zauzet termin.
• Napišite funkciju slobodni_termini(termini) koja vraća novu listu rednih brojeva slobodnih
termina. Termini se korisniku prikazuju brojevima od 1 do 10.
• Napišite funkciju rezerviraj_termin(termini, broj_termina). Ako je broj od 1 do 10 i termin
je slobodan, funkcija upisuje 1 na odgovarajući indeks postojeće liste i vraća True. Ako je
termin zauzet ili je broj izvan raspona, funkcija vraća False.
• U glavnom programu prikažite slobodne termine. Ako ih ima, zatražite broj termina,
ispišite je li rezervacija uspjela i ponovno prikažite slobodne termine. Ako slobodnih
termina nema, ispišite odgovarajuću poruku."""

from random import randint

def slobodni_termini(termini):
    return [i + 1 for i, t in enumerate(termini) if t == 0]

def rezerviraj_termin(termini, broj_termina):
    if 1 <= broj_termina <= 10 and termini[broj_termina - 1] == 0:
        termini[broj_termina - 1] = 1
        return True
    return False

termini = [randint(0, 1) for _ in range(10)]
print("Slobodni termini:", slobodni_termini(termini))

if slobodni_termini(termini):
    while True:
        try:
            broj_termina = int(input("Unesite broj termina koji želite rezervirati: "))
            break
        except ValueError:
            print("Neispravan unos. Unesite cijeli broj od 1 do 10.")
    if rezerviraj_termin(termini, broj_termina):
        print("Rezervacija uspješna.")
    else:
        print("Rezervacija nije uspješna.")
    print("Slobodni termini:", slobodni_termini(termini))
else:
    print("Nema slobodnih termina.")
    
