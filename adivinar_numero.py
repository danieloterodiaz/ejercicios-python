# Juego: adivina el numero secreto entre 1 y 100 con pistas
import random
secreto = random.randint(1, 100)
intentos = 1
num = int(input("Adivina el numero: "))
while not num == secreto :
    print("No es ese.")
    if num <1 or num >100:
        print ("El numero es entre 1-100")
    if num > secreto:
        print ("'Pista' El numero es mas pequeño")
    else:
        print (" 'Pista' El numero es mas grande")
    num = int(input("Adivina el numero: "))
    intentos = intentos +1
print("¡Acertaste!")
print ("Cantidad de intentos: ", intentos)
