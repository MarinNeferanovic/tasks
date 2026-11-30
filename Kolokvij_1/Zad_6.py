"""Napišite program kolokvij1_zd06.py koji ispisuje matricu dimenzije 20 x 20 koja na glavnoj dijagonali
ima 1 a na svim ostalim pozicijama 0. Npr. ispis može izgledati ovako, bez razdavajanja razmacima)
(obavezno korištenje barem jedne petlje):"""

for a in range(20):
    print( "0" * a + "1" + "0" * (19 - a))