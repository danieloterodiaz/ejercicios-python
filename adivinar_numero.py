# Juego: adivina el numero secreto entre 1 y 100 con pistas
import random
secreto = random.randint(1, 100)
intentos = 1
num = input("Adivina el numero: ")
while not num.isdigit():
    print("Eso no es un numero")
    num = input("Adivina el numero: ")
num = int(num)
while not num == secreto :
    print("No es ese.")
    if num <1 or num >100:
        print ("El numero es entre 1-100")
    elif num > secreto:
        print ("'Pista' El numero es mas pequeño")
    else:
        print (" 'Pista' El numero es mas grande")
    num = input("Adivina el numero: ")
    while not num.isdigit():
        print("Eso no es un numero")
        num = input("Adivina el numero: ")
    num = int(num)
    intentos = intentos +1
print("¡Acertaste!")
print ("Cantidad de intentos: ", intentos)
