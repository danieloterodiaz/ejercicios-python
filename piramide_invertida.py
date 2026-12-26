# Dibuja una piramide invertida de numeros con las filas que pidas
num1 = int(input("Inserte numero: "))
for i in range(num1,0,-1):
    for k in range(i,0,-1):
        print(k, end=' ')
    print()
