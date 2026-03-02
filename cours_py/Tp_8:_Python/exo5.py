# Exercice 5 : Recherche de doublons dans une liste (Boucle et Vérification) 
listDepart=[]
for i in range(7):
    for nombre in range(7):
        nombre= float(input("Veuiller des nombres pour remplir la liste  "))
        listDepart.append(nombre)
        print(f"liste initiale avant recherche et verification {listDepart}")
    
    if len(listDepart) != len(set(listDepart)):
        print("Doublon trouver")
    else:
        print("aucun doublon")
        break
    break
