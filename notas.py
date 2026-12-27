# Pide una nota y dice la calificacion
nota = float(input("Introduce la nota: "))
if nota >= 9:
    print("Sobresaliente")
elif nota >= 7:
    print("Notable")
elif nota >= 5:
    print("Aprobado")
else:
    print("Suspendido")
while nota < 0 or nota > 10:
    print("Nota no valida.")
    nota = float(input("Introduce la nota: "))    
