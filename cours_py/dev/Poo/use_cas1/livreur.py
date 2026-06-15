from restaurant import restaurants

class livreurs:

    def __init__(self, nom, prenom, address, position):
        self.nom = nom
        self.prenom = prenom
        self.address = address
        self.position = position

    def confirmation(self, commande):
        print(f"{commande} a ete livre avec succes par {self.nom}")
        

# créer un restaurant
restaurant1 = restaurants("Le restaurant Chez Mario", "Grand Yoff", "Thiep")

# créer un livreur
livreur1 = livreurs("Ba", "Jules", "GY", "En livraison")

# afficher commande restaurant
restaurant1.accepte_commandes()

# confirmation livraison
livreur1.confirmation("Thiep")
