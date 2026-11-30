# Import du module json (slide 33)
import json

# Liste de dictionnaires (slide 32) 
C=[
    {"nom": "compte1", "solde": 3000},
    {"nom": "compte2", "solde": 500},
    {"nom": "compte3", "solde": 1500},
]


# Fonction avec typage (slide 41) 
def deposer(c: dict, somme: float) -> str:
    # condition if (slide 35), opérateurs logiques (slide 34)
    if not isinstance(somme, (int, float)) or somme <= 0:
        return json.dumps({"erreur": "montant invalide"})
    c["solde"] = c["solde"] + somme  # modification d'un dictionnaire (slide 31)
    return json.dumps({"compte": c["nom"], "solde": c["solde"]})  # json.dumps (slide 33)


def retirer(c: dict, somme: float) -> str:
    #  if/elif/else slide 35
    if not isinstance(somme, (int, float)) or somme <= 0:
        return json.dumps({"erreur": "montant invalide"})
    elif somme > c["solde"]:
        return json.dumps({"erreur": "solde insuffisant"})
    c["solde"] = c["solde"] - somme
    return json.dumps({"compte": c["nom"], "solde": c["solde"]})  # json.dumps (slide 33)


def afficher(c: list) -> str:
    # Compréhension de liste (slide 39)
    total = sum([compte["solde"] for compte in c])
    print("Solde total :", total)  # affichage demandé par l'énoncé (print, slide 16)
    return json.dumps({"total": total})  # json.dumps (slide 33)


def filtre1000(c: list) -> str:
    #  Compréhension de liste (slide 39)
    resultat = [
        {"compte": compte["nom"], "solde": compte["solde"]}
        for compte in c
        if compte["solde"] >= 1000
    ]
    return json.dumps(resultat)  # json.dumps (slide 33)


def trier(c: list) -> str:
    # Fonction  lambda (slide 42)
    tries = sorted(c, key=lambda compte: compte["solde"], reverse=True)
    resultat = [{"compte": compte["nom"], "solde": compte["solde"]} for compte in tries]
    return json.dumps(resultat)  # json.dumps (slide 33)


# Point d'entrée du programme (slide 55)
if __name__ == "__main__":
    print(deposer(C[0], 500))
    print(retirer(C[1], 200))
    print(retirer(C[1], 9999))  
    print(afficher(C))
    print(filtre1000(C))
    print(trier(C))