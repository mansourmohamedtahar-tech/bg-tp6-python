import json

compte1 = {"nom": "compte1", "solde": 1000}
compte2 = {"nom": "compte2", "solde": 500}
compte3 = {"nom": "compte3", "solde": 3000}


C = [
    {"nom": "compte1", "solde": 1000},
    {"nom": "compte2", "solde": 500},
    {"nom": "compte3", "solde": 3000}
]

def deposer(c: dict, somme: float):
    if somme > 0:
        c["solde"] += somme

    return {"compte": c["nom"], "solde": c["solde"]}


def Retirer(c: dict, somme: float):
    if somme > 0 and somme<=c["solde"]:
        c["solde"] -= somme

    return {"compte": c["nom"], "solde": c["solde"]}

def Afficher(C:list):
    somme=0
    for compte in C:
        somme=somme+compte["solde"]
 
    return {"somme": somme}   



def filtre1000(c: list):
    resultat = []

    for compte in c:
        if compte["solde"] >= 1000:
            resultat.append(compte)

    return resultat


def trier(c: list):
    return sorted(c, key=lambda compte: compte["solde"], reverse=True)


print(deposer(C[0], 500))
print(Retirer(C[1], 200))
print(Afficher(C))
print(filtre1000(C))
print(trier(C))