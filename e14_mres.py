#E14_MRES ALMACEN DE CARACTERES EN CADENA

import pyfiglet

titulo = pyfiglet.figlet_format("MARIA")
print(titulo)

key = "contraseña"
password = input("Introduce la contraseña: ")
while password != key:
  print("La contraseña no coincide")
  password = input("Introduce la contraseña: ")
print("La contraseña coincide")

