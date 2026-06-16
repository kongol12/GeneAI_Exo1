import random
#NOTRE VARIABLE QUI VA STOCKER LE NOMBRE ALÉATOIRE ENTRE 1 ET 100
number = random.randint(1, 100)
#LA FONCTION RANDINT() EST UTILISÉE POUR GÉNÉRER UN NOMBRE ALÉATOIRE ENTRE 1 ET 100 INCLUS.

print("Bienvenue dans Guess the Number")
#LA FONCTION PRINT() EST UTILISÉE POUR AFFICHER UN MESSAGE DE BIENVENUE À L'UTILISATEUR.
while True:
    guess = int(input("Devinez un nombre au choix: "))
#ici, LA FONCTION INPUT() EST UTILISÉE POUR DEMANDER À L'UTILISATEUR DE DEVINER UN NOMBRE, ET LA FONCTION INT() CONVERTIT LA CHAÎNE DE CARACTÈRES EN UN ENTIER.
    if guess < number:
        #ici, LA CONDITION IF EST UTILISÉE POUR VÉRIFIER SI LE NOMBRE DEVINÉ EST INFÉRIEUR AU NOMBRE ALÉATOIRE. SI C'EST LE CAS, UN MESSAGE EST AFFICHÉ POUR INFORMER L'UTILISATEUR QUE LE NOMBRE EST TROP PETIT.
        
        print("Le nombre est trop petit")
    elif guess > number:
        print("Le nombre est trop grand")
    else:
        print("Bravo ! Vous avez deviné le nombre.")
        break