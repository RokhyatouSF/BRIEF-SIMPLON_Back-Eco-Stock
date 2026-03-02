stockage ={}
nombreProduit= int(input("Veuillez nous dire combien de type de produits avez vous "))
for i in range(nombreProduit):
    for stocke in range(nombreProduit):
        stocke= str(input("Veuillez remplir votre stockage "))
        stockage[stocke] = nombreProduit
        print(stockage)
        
    nombreVendu= int(input("combien de produit avez vous vendus "))
    Stoc_restant = len(stocke) - nombreVendu
    if Stoc_restant < 10:
     print("Attention : stock faible, penser au réapprovisionnement.",)
     
    else:
        print("Votre stock est important")
    break
