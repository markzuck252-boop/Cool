# Go  pour le programme 

# d'abord dire boujour à la personne (c'est important)
def salutation():
    print("Salut à toi, comment vas-tu ?")
    a = str(input())
    if a == "bien":
        print(demarage())
    else:
        print("Force à toi mon reuf")


# le pourquoi nous somme là (la fonction du calcule de la moyenne)
def calcule():
    # pour les maths
    print("Entre ta note de maths")
    maths = float(input())
    M = (maths*5)
    # pour la physique
    print("Entre ta note de physique-chimie")
    physique = float(input())
    p = (physique*5)
    # pour la svt
    print("Entre ta note de SVT")
    svt = float(input())
    SVT = (svt*4)
    # pour l'anglais
    print("Entre ta note d'Anglais")
    ang = float(input())
    Ang = (ang*3)
    # Pour l'histoire
    print("Entre ta note de géographie")
    géo = float(input())
    géo = (géo*3)
    # Pour le français / philosophie
    print("Entre ta note de français")
    fr = float(input())
    FR = (fr*3)
    # Pour l'EPS
    print("Entre ta note d'EPS")
    eps = float(input())
    EPS = (eps*2)

    # le calcule 
    Calcule = (M + p + SVT + Ang + géo + FR + EPS)
    resulte = (Calcule / 25)
    print("Ta moyenne générale est de : ", resulte)

# la fonction demarage()
def demarage():
    print("Cool, alors on peut commencer ?")
    response = str(input())
    if response == "oui":
        print(calcule())
    else:
        print(quitte())

# la fonction quitte
def quitte():
    print("Mon reuf dégage, et va loin")

# declaration de fonction(s)
salutation()



