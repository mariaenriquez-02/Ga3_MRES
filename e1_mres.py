#E1 MRES Listado de empleados

print(" Reguistro de Asistencias ")
total_empleados = int(input(" Ingrese el numero de empleados"))
contador = 0

asistencia = []
while contador < total_empleados:
 nombre = input(" Ingrese el nombre de empleados: ")
asistencia.append(nombre)
print(" El nombre ha sido rteguistrado. ")
contador += 1
print(" Listado completado: ")
for persona in asistencia:
 print("- " + persona)