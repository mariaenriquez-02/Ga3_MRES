#E16 MRES PALABRA INTRODUCIDA


import pyfiglet

titulo = pyfiglet.figlet_format("MARIA")
print(titulo)



palabra_usuario = input("Ingresa una palabra: ").strip()

for caracter in palabra_usuario[::-1]:
 print(f"{caracter}")