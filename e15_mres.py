#E15 MRES MOSTRAR SI ES NUMERO PRIMO O NO




import pyfiglet

titulo = pyfiglet.figlet_format("MARIA")
print(titulo)

n = int(input("Introduce un número: "))
primo = n > 1
for i in range(2, n):
    if n % i == 0:
        primo = False
        break
print("Es primo" if primo else "No es primo")


