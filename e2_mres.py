#E2 MRES LISTADO DE TAREAS PENDIENTES

print(" Reguistro de tareas ")
cantidad = int(input(" ¿Cuantas tareas deseas: "))
tareas = []
for i in range (cantidad):
    tarea = input(f" Ingrese la tarea #{i + 1}: ")
    tareas. append(tarea)
print(" Tarea reguistradas: ")
for i in range(len(tareas)):
 print(f"Tarea {i + 1}: {tareas[i]}")
