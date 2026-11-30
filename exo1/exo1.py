# Import du module json (slide 33)
import json

#cree un tuple slide 28
students = [
    (1000, "JOHN", "DOE", 14, 5),
    (2000, "BOB", "CARLTON", 7, 1),
    (3000, "RAYANE", "SMITH", 13, 3),
]


# Définition d'une fonction avec typage des paramètres et du retour (slides 40)
def B(moyenne: float) -> bool:
    return moyenne >= 10


def A(students: list) -> str:
    # Compréhension de liste (slide 39) 
    total = sum([s[3] * s[4] for s in students])
    coef = sum([s[4] for s in students])
    moyenne = total / coef  # Opérateurs arithmétiques (slide 34)

    # Liste de dictionnaires (slide 32)
    # Appel de B + condition if/else  (slide 35)
    resultats = [
        {"mat": s[0], "result": "ADMIS" if B(moyenne) else "AJOURNE"}
        for s in students
    ]
    # return de json slide 33
    return json.dumps(resultats)


def C():
    # Boucle for (slide 38) : parcours de chaque étudiant
    for s in students:
        # Condition if/else (slide 35) 
        resultat = "ADMIS" if B(s[3]) else "AJOURNE"
        print(f"{s[0]}: {resultat}")  # print (slide 16)


# Point d'entrée du programme (slide 55)
if __name__ == "__main__":
    print(A(students))
    C()