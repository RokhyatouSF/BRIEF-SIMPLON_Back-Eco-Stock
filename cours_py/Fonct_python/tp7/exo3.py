def pairs(nombre):
    if nombre % 2 == 0:
        nombrett= True
    else:
        nombrett = False
    return nombrett

nombre=input("veuillez donner un nombre ")
while not nombre.replace('.','').replace('-','').isdigit():
    print("Ce que vous avez saisi n'est un nombre ")
    nombre=input("Fait attention!, veuillez redonner un nombre")

nombre=float(nombre)

if pairs(nombre):
    print(f"Ce nombre {nombre} est pair ")
else:
    print(f"Ce nombre {nombre} est impair")