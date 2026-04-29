#E9_MRES CUENTA DE ATRAS DESDE NUMERO POSITIVO


numero = int(input("Introduce un numero entero positivo:"))

cuenta_atras = [str(i) for i in range(numero, -1, -1)]
resultado = ", ".join(cuenta_atras)
print(resultado)