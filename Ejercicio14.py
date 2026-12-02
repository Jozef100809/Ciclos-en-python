op = ""


while op != "salir":
    op = input("Escribe 'hola' o 'salir': ")

    if op == "hola":
        print("¡Hola, mucho gusto!")
    elif op != "salir":
        print("Opción no válida")

print("Hasta luego")