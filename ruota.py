import random

giri = 5000
conteggio = {
    "10": 0,
    "25": 0,
    "100": 0,
    "fermo": 0
}


def gira_ruota():

    numero = random.randint(1, 100)

    if numero >= 1 and numero <= 50:
        return "10"
    elif numero >= 51 and numero <= 80:
        return "25"
    elif numero >= 81 and numero <= 95:
        return"100"
    else:
        return "fermo"
         
for i in range(giri):
    risultato = gira_ruota()
    conteggio[risultato] += 1

for chiave, valore in conteggio.items():
    percentuale = (valore / giri) * 100
    print(f"{chiave}: {valore} volte ({percentuale:.1f}%)")