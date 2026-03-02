Nombre=int(input("Veuillez saisir un nombre positif "))
while Nombre < 0 and not Nombre.isnumeric():
    Nombre=int(input("Veuillez saisir un nombre positif "))

factoriel = 1

for i in range(1,Nombre + 1):
    factoriel = factoriel * i
       
print(f"le factoriel de {Nombre} est {factoriel}")
