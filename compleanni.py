import random

persone = 23
prove = 10000
coincidenze = 0


for i in range(prove):
    lista = []
    for p in range(persone):
        lista.append(random.randint(1, 365))

    if len(set(lista)) < len(lista):
        coincidenze += 1 

percentuale = (coincidenze / prove) * 100
print(f"probabilità di coincidenze con {persone} persone: {percentuale}%")
