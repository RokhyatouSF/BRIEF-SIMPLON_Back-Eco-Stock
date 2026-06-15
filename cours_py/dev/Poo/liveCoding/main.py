class Taches:
    def __init__(self, titre, description, categorie):
        """Construteur Taches"""
        self.titre = titre 
        self.description = description
        self.categorie = categorie
    
    def __str__(self):
        """Pour afficheer les objets  creer"""
        return f"{self.categorie} | {self.titre} : {self.description}"
    

class depenses(Taches):
    def __init__(self,  titre, description, categorie, montant):
        super().__init__(categorie,titre,description)
        self.montant = montant

    def __str__(self):
        return f"{self.titre} | {self.description} | {self.categorie} | {self.montant}"



# tache = Taches('Veille', 'POO a reviser', 'Etudes')
# print(tache)


class Categories:
    def __init__(self):
        """Construteur categorie"""
        self.categories = []

    def ajouterCategorie(self , nom):
        """Ajouter une categorie"""
        if nom in self.categories:
            print("Categorie existant")
        else:
            self.categories.append(nom)
            print("Categorie ajoutee avec succes ")

    def modifier(self, nouveau_nom, nom):
        """Modfier une categorie"""
        if self.categories == []:
            print("liste vide")
        else:
            for categorie in self.categories:
                if nom == categorie:
                    categorie = nouveau_nom
                    print("categorie modifier avec succes")
                else:
                    print("Nom invalide")

    def supprimer(self,nom):
        """Supprimer une categorie dans la liste des categories"""
        if nom in self.categories:
            self.categories.remove(nom)
            print("Categorie bien supprimee")
        else:
            print("Categorie introuvable")

    def liste_categories(self):
        """Liste des categories"""
        if self.categories == []:
            print("Liste vide")
        else:
            for categorie in self.categories:
                print(categorie)

class gestionDepense:
    """Gestion de depense on gere la logique pour une depense (avec toutes les methodes de la classe categorie)"""
    def __init__(self):
        self.liste_depense = []
        self.liste_categories = Categories()


    def ajoute_depense(self, titre, description, montant, categorie):
        if  not titre.isalpha():
            raise ValueError("Titre doit etre une chaine de caractere")

        if not description.isalpha():
            raise ValueError("Description doit etre une chaine de caractere")
        
        if not montant.isdigit() and montant < 0:
            raise ValueError("Le montant doit etre positive et est constituee de chiffre")

        if categorie not in self.liste_categories.categories:
            raise ValueError("La categorie n'existe pas dans la la liste des categories")
        
        depense = depenses(titre, description, montant, categorie)
        self.liste_depense.append(depense)
        print("Depense ajoutee avec succes !")


    def modifier_depense(self, indice_depense, nouveau_titre = None, novelle_description =None, nouveau_montant = None, nouvelle_categorie = None):
        """Modifier un/ des parametres d'une depense au choix"""
        if self.liste_depense == []:
            print("Liste des depenses est vide")
        else:
            for indice, depense in enumerate(self.liste_depense,1):
                #Enumerate permet de parcourir la liste en accedant aux indices(position)
                print(f"La liste des depenses : {indice}. {depense}")

            if indice_depense > len(self.liste_depense) or indice_depense < 1:
                print("Cet indice n'existe pas dans cette liste")
            else:
                if nouveau_titre != None and nouveau_titre !="":
                    self.liste_depense[indice_depense].titre = nouveau_titre

                if  novelle_description != None and novelle_description !="":
                    self.liste_depense[indice_depense].description = novelle_description

                if nouveau_montant != None and nouveau_montant !="":
                    self.liste_depense[indice_depense].montant = nouveau_montant

                if nouvelle_categorie != None and nouvelle_categorie !="":
                    self.liste_depense[indice_depense].categorie = nouvelle_categorie
                print("Depense modifiee")

    def listeDepenses(self):
        if self.liste_depense == []:
            print("La liste est vide")
        else:
            for depense in self.liste_depense:
                print(f"La liste des depenses {depense}")


class menu:
    def __init__(self):
        self.gestion_depense = gestionDepense()

    def lancer(self):
        while True:
            print("1. Ajout depense \n"\
            "2. Modifier une depense \n"\
            "3. Liste des depenses\n"\
            "4. Ajouter d'une categorie \n"\
            "5. Modification categorie \n"\
            "6. Suppression d'une categorie \n" \
            "7. Quitter")
        
            choix = input("Veuillez entrer un nombre : ")

            match choix:
                case "1":
                    titre = input("Titre : ")
                    description = input("Description : ")
                    montant = input("Montant : ")
                    Categorie = input("Categorie : ")
                    self.gestion_depense.ajoute_depense(titre, description, montant, Categorie)            

                case "2":
                    indice = int(input("Indice : "))
                    titre = input("Titre : ")
                    description = input("Description : ")
                    montant = input("Montant : ")
                    Categorie = input("Categorie : ")
                    self.gestion_depense.modifier_depense(indice,titre,description,montant,Categorie)

                case "3":
                    self.gestion_depense.listeDepenses()

                case "4":
                    nom = input("Nom : ")
                    self.gestion_depense.liste_categories.ajouterCategorie(nom)

                case "5":
                    nom = input("Nom : ")
                    nouveau_nom = input("Nouveau Nom : ")
                    self.gestion_depense.liste_categories.modifier(nouveau_nom, nom)

                case "6":
                    nom = input("Nom de la categorie a supprimer")
                    self.gestion_depense.liste_categories.supprimer(nom)

                case "7":
                    exit()


menu = menu()
menu.lancer()