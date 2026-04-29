#E 10 MRES CALCULO DE INVERSION


cantidad = float(input("¿Cantidad a invertir? "))
interes = float(input("¿Interés porcentual anual? "))
años = int(input("¿Años? ") )
for i in range(1):
 cantidad *= 1 + interes / 100
print("Capital tras 1 año: " + str(cantidad))
for i in range(1, años):
 cantidad *= 1 + interes / 100
print("Capital tras " + str(i+1) + " años: " + str(cantidad))