class prouits:
    def __init__(self,nom,prix):
        self.nom = nom
        self.prix = prix

class commandes:
    def __init__(self):
        self.panier = []

    def ajoute_produit(self,prdduits):
        self.panier.append(prdduits)
        print(f"le produit {prdduits.nom} est ajouter avec succes!")
    
    def calcule_total(self):
        total = 0
        for article in self.panier:
            total += article.prix
        print(f"Le montant total est {total}")

produit1 = prouits("Coque Simple", 5000)
produit2 = prouits("Coque Personnalisée", 7000)
commande = commandes()

commande.ajoute_produit(produit1)
commande.ajoute_produit(produit2)
commande.calcule_total()
