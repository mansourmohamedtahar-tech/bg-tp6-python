import json

students =[(1000,"JOHN","DOE",14,5),(2000,"BOB","CARLTON",7,1),(3000,"RAYANE","SMITH",13,3)]

def A(students:list):

    resultat = []

    for student in students:
        mat = student[0]
        note = student[3]

        if B(note):
            decision = "ADMIS"
        else:
            decision = "AJOURNE"

        resultat.append({"mat": mat, "result": decision})

    return resultat


  


def B(note:float):
  if note>=10 :
    return True
  else:
    return False


def C(students: list):
    for student in students:
        mat = student[0]
        note = student[3]

        if B(note):
            print(f"{mat}: ADMIS")
        else:
            print(f"{mat}: AJOURNE")


students = [
    (1000, "JOHN", "DOE", 14, 5),
    (2000, "BOB", "CARLTON", 7, 1),
    (3000, "RAYANE", "SMITH", 13, 3)
]

print(A(students))
C(students)
  