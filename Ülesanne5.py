from random import randint

töötjad = int(input("Sisesta töötajate arv: "))
A = float(input("Sisesta kekmine palk >1000 : "))

pensioniealised = 0
suurepalgaga = 0

for i in range(töötjad):
    palk = randint(1000, 5000)
    vanus = randint(18, 70)
    
    if vanus >= 65:
        pensioniealised += 1
    
    if palk > A:
        suurepalgaga += 1

print("Pensioniealiste arv:", pensioniealised)
print("Suurepalgaga töötajate arv:", suurepalgaga)