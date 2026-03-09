asientos = [[0 for j in range(4)] for i in range(3)]

f = int(input("Ingrese fila (0 a 2): "))
c = int(input("Ingrese columna (0 a 3): "))

if 0 <= f <= 2 and 0 <= c <= 3:
    asientos[f][c] = 1
    print(f"\nAsiento [{f}][{c}] reservado con éxito.\n")
else:
    print("\nError: Fila o columna fuera de rango.\n")

print("Estado actual de la sala:")
print("-------------------------")
for i in range(3):
    for j in range(4):
        print(asientos[i][j], end=" ")
    print()
print("-------------------------")
    