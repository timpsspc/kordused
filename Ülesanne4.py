from random import randint

L = int(input("Sisesta tulpade arv: "))
H = int(input("Sisesta ridade arv: "))

for i in range(H):
    for j in range(L):
        arv = randint(10, 99)
        print(arv, end=" ")
    print()
