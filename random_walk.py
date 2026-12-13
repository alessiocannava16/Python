import random

def simula_walk(prezzo_iniziale = 100, giorni = 252):
    prezzo = prezzo_iniziale
    storico = [prezzo]

    for _ in range(giorni):
        passo = random.choice([-1, 1])
        prezzo += passo
        storico.append(prezzo)

    return storico

risultati = simula_walk()
prezzo_finale = risultati[-1]
massimo = max(risultati)
minimo = min(risultati)
variazione_pct = ((prezzo_finale - risultati[0]) / risultati[0]) * 100
print(f"Prezzo iniziale: {risultati[0]}")
print(f"Prezzo finale: {prezzo_finale}")
print(f"Massimo: {massimo}")
print(f"Minimo: {minimo}")
print(f"Variazione %: {variazione_pct:.2f}")
