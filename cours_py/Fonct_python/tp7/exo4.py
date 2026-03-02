def indiceMasseCorporelle(poids,taille):
    imc= poids/(taille*taille)
    return imc

poids=input("Veuillez nous votre poids ")
taille=input("Veuillez nous votre taille ")


while not poids.replace('.','').replace('-','').isdigit() or not taille.replace('.','').replace('-','').isdigit():
    print("Erreur, vous avez entre autre choses qui n'est pas un nombre ")
    poids=input("Veuillez nous redonner votre poids ")
    taille=input("Veuillez nous redonner votre taille ")
poids=float(poids)
taille=float(taille)
print(f"Votre indice Masse Corporelle {indiceMasseCorporelle(poids,taille)}")