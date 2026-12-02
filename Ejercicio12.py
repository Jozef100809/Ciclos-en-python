n = int(input("Ingrese el número mágico(del 1 al 10)"))
N = 7

while n != N:
    if n > N:
        print("Muy alto")
        n = int(input("Ingrese el número mágico(del 1 al 10)"))
    else:
        print("Muy bajo")
        n = int(input("Ingrese el número mágico(del 1 al 10)"))
        
print("¡Bien hecho, era 7!")