import random

number = random.randint(1, 100)

print("Bienvenue dans Guess the Number")

while True:
    guess = int(input("Devinez le nombre : "))

    if guess < number:
        print("Trop petit")
    elif guess > number:
        print("Trop grand")
    else:
        print("Correct !")
        break