#E8 MRES NUMERO ENTERO E IMPARES DESDE EL 1

numero = int(input("Introduce un numero entero:"))

for impar in range(1 , numero):

 if impar % 2 != 0:

  print(impar , end=",")

else:

 exit()