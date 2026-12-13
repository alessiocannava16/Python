import random 

tentativi = [10, 100, 1000, 100000]

for n in tentativi:
    totale = 0
    for i in range(n):
        dado1 = random.randint(1, 6)
        dado2 = random.randint(1, 6)
        totale += dado1 + dado2

    media = totale / n
    errore = abs(media - 7.0)
    print(f"Lanci: {n} | Media: {media:.2f} | Errore da 7.0: {errore:.2f}")