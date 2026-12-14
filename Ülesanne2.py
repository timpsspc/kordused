aasta_kulu = 0
from random import randint

#kõik 12 kuud
for kuu in range(12):
    kuu_kulu = 0

    #igas kuus 5 kulu
    for i in range(5):
        kulu = randint(1, 100)
        kuu_kulu = kuu_kulu + kulu
    print(kuu + 1, ". kuu kulu:", kuu_kulu)
    aasta_kulu = aasta_kulu + kuu_kulu

#arvutame keskmise kulu
keskmine = aasta_kulu / 12
print("Aasta keskmine kulu kuus:", round(keskmine, 2))
