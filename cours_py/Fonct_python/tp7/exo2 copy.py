def multiplication(nombre1,nombre2):
    return nombre1 * nombre2

nombres1=(input("Veuillez saisir deux nombres "))
nombres2=(input("Veuillez saisir deux nombres "))
while not nombres1.replace('.','').replace('-','').isdigit() or not nombres2.replace('.','').replace('-','').isdigit():
    print("Mettre des nombres pour qu'on puisse calculer")
    nombres1=(input("Veuillez resaisir deux nombres "))
    nombres2=(input("Veuillez resaisir deux nombres "))
nombres1=float(nombres1)
nombres2=float(nombres2)
print(multiplication(nombres1,nombres2))