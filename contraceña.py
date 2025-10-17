#Tabla de multiplicar hasta N: Pide un número
# por teclado y luego pide el límite de la tabla.
# Crea la tabla de multiplicar desde 1 hasta N para el número en cuestión.


# Contraseña predefinida
CONTRASENA_CORRECTA = "12345"

print("=== ACCESO AL ÁREA PROTEGIDA ===")

# Pedir datos al usuario
nombre = input("Introduce tu nombre de usuario: ")
contrasena = input("Introduce tu contraseña: ")

# Verificar si la contraseña es correcta
if contrasena == CONTRASENA_CORRECTA:
    print(f"Bienvenido {nombre}")
else:
    print("Contraseña incorrecta. Acceso denegado.")
