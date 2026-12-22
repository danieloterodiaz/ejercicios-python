
# Muestra 5 tablas de multiplicar a partir del número que escribas


num1 = int(input("Inserte numero: "))
print (" --TABLA DE MULTIPLICAR---")
for i in range(num1,num1+5):
    print ("--TABLA del", i, " ---")
    for k in range(1, 11):
        print (i, "x" ,k, "=",i*k)
    
