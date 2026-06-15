class restaurants:

    def __init__(self, nom, address, commande):
        self.nom = nom
        self.address = address
        self.commande = 'En preparation'

    def accepte_commandes(self):
        print(f"{self.nom} a accepte la commande {self.commande}")
