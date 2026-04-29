#E11 MRES MOSTRAR TRIANGULO DE NUMEROS


n = int(input("Ingresa la altura del triángulo (número de filas): "))
for i in range(1, (n * 2), 2):
    for j in range(i, 0, -2):
        print(j, end=" ")
    print("")