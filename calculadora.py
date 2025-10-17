#Crea un programa que permita realizar diversas operaciones 
# con dos números que se introducen por el teclado. Multiplicado,
# división, suma, resta, módulo o resto, raiz cuadrada y potencia


import math

print("=== CALCULADORA DE NuMEROS ===")

# Solicitar los números
num1 = float(input("Introduce el primer numero: "))
num2 = float(input("Introduce el segundo numero: "))

# Mostrar el menu de opciones
print("""
Elige la operacion que deseas realizar:
1. Suma
2. Resta
3. Multiplicacion
4. División
5. Módulo o resto
6. Raíz cuadrada
7. Potencia
""")

opcion = input("Opcion: ")

# Realizar la operación seleccionada
if opcion == "1":
    print(f"La suma es: {num1 + num2}")
elif opcion == "2":
    print(f"La resta es: {num1 - num2}")
elif opcion == "3":
    print(f"La multiplicación es: {num1 * num2}")
elif opcion == "4":
    if num2 != 0:
        print(f"La división es: {num1 / num2}")
    else:
        print("Error: no se puede dividir entre cero.")
elif opcion == "5":
    if num2 != 0:
        print(f"El modulo o resto es: {int(num1) % int(num2)}")
    else:
        print("Error: no se puede calcular el módulo con divisor cero.")
elif opcion == "6":
    if num1 >= 0:
        print(f"La raiz cuadrada del primer número es: {math.sqrt(num1)}")
    else:
        print("Error: no se puede sacar raiz cuadrada de un numero negativo.")
    if num2 >= 0:
        print(f"La raíz cuadrada del segundo numero es: {math.sqrt(num2)}")
    else:
        print("Error: no se puede sacar raiz cuadrada de un numero negativo.")
elif opcion == "7":
    print(f"{num1} elevado a {num2} es: {math.pow(num1, num2)}")
else:
    print("Opción no válida.")
