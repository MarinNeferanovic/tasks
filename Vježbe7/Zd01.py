"""napisi program koji napravi listu od 100 brojeva od 1 do 100. ispisi svaki broj koji je veći od 50 i ispisati koliko takvih brojeva ima u listi. ako se broj ponavlja pribroji ga."""
from random import *
zbrojevi=[]
for i in range(100):
    zbrojevi.append(randint(1, 100))
print(zbrojevi)

count = 0
for i in range(len(zbrojevi)):
    if zbrojevi[i] > 50:
        print(zbrojevi[i])
        count += 1

print("Broj brojeva većih od 50:", count)
