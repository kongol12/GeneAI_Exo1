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
        print("Le nombre est trop petit")
        #ici, LA FONCTION PRINT() EST UTILISÉE POUR INFORMER L'UTILISATEUR QUE LE NOMBRE DEVINÉ EST TROP PETIT.

    elif guess > number:
        print("Le nombre est trop grand")
        #affichage d'un message pour informer l'utilisateur que le nombre deviné est trop grand.

    else:
        print("Bravo ! Vous avez deviné le nombre.")
        #affichage d'un message pour informer l'utilisateur qu'il a deviné le nombre correctement.

        break
    #LA BOUCLE WHILE CONTINUE JUSQU'À CE QUE L'UTILISATEUR DEVINE LE NOMBRE CORRECTEMENT, ET LE MOT-CLÉ BREAK EST UTILISÉ POUR SORTIR DE LA BOUCLE LORSQUE LE NOMBRE EST DEVINÉ.