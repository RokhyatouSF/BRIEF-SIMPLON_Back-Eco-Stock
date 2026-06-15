from abc import ABC, abstractmethod

class Article(ABC):
    @abstractmethod
    def presenter(self):
        pass

class Coque(Article):
    def __init__(self,marque,couleur):
        """ co """
        self.marque = marque
        self.couleur = couleur

    
    def presenter(self):
        return f"Coque {self.marque} - Couleur {self.couleur}"

class Accessoire(Article):
    def __init__(self,nom,prix):
        self.nom = nom
        self.prix = prix

    def presenter(self):
        return f"Accessoire : {self.nom} - Prix : {self.prix} FCFA"

# coque = coque("Samsung","Noir")
# coque.presenter()
# accessoire = accessoire("Casque", 3000)
# accessoire.presenter()

class panier(Article):
    def __init__(self):
        self.panier = []

    def ajouter(self,article):
        self.panier.append(article)

    def __add__(self, autre_panier):
        nouveau_panier = panier()
        nouveau_panier.panier = self.panier + autre_panier.panier
        return nouveau_panier
    
    def __len__(self):
        return len(self.panier)
    
    def afficherPanier(self):
        if self.panier == []:
            print("Votre panier est vide")
        else:
            print("Votre panier contient :")
            for article in self.panier:
                print(f" {article.presenter()} \n")

panier1 =panier()  
panier2 = panier()

coque = Coque("Samsung","Noir")
coque.presenter()
accessoire = Accessoire("Casque", 3000)
accessoire.presenter()

panier0 =panier()
accessoire = Accessoire("ecran", 10000)
panier0.ajouter(accessoire)
panier1.ajouter(coque)
panier2.ajouter(accessoire)

panier3 = panier1 + panier2 + panier0
panier3.afficherPanier()
print(f" Le nombre d'articles : {len(panier3)}")