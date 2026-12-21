"""Napišite program vjezba10_zd02.py koji u datoteci ulaz2.txt pronalazi i ispisuje sve
znakove koji se pojavljuju dva ili više puta. Ako takvih znakova nema, ispišite
odgovarajuću poruku."""

from pathlib import Path

with Path(__file__).with_name("Ulaz2.txt").open(encoding="utf-8") as f:
    content = f.read()

char_count = {}
for char in content:
    char_count[char] = char_count.get(char, 0) + 1

repeated_chars = [char for char, count in char_count.items() if count >= 2]

if repeated_chars:
    print("Znakovi koji se pojavljuju dva ili više puta:")
    for char in repeated_chars:
        print(char)
else:
    print("Nema znakova koji se pojavljuju dva ili više puta.")
