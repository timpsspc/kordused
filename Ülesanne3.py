M = float(input("Sisesta riidetüki pikkus meetrites: "))

while M > 0:
    pikkus = float(input("Kui pika tüki soovid lõigata? "))
    if pikkus <= M:
        M = M - pikkus
        print("Tükk lõigatud. Materjali jäi alles:", round(M, 2), "m")
    else:
        print("Materjali ei ole piisavalt.")
print("Materjal on otsas.")
