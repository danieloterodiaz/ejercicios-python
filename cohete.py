# Dibuja un cohete con el tronco tan alto como el numero que escribas
num1 = int(input("Inserte un numero: "))
print (" /\\ ")
print ("/  \\")
for i in range(num1):
    print ("|  |")
print ("/__\\")
print (" [] ")
for j in range(num1*2):
    print (" ** ")
    
