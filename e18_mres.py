# E18 MRES MOSTRAR #TODO HASTA DECIDIR SALIR



import pyfiglet

titulo = pyfiglet.figlet_format("MARIA")
print(titulo)

from colorama import init, Fore, Back, Style

while True:
    entrada = input("Dime algo (escribe 'salir' para terminar): ")
    if entrada.lower() == "salir":
        break
