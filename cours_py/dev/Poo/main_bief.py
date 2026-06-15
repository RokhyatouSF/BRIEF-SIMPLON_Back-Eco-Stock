from abc import ABC, abstractmethod

class Document(ABC):
    def __init__(self,titre, auteur, categorie):
        self.titre = titre
        self.auteur = auteur
        self.categorie = categorie
        self.disponiblite = True

    @abstractmethod
    def Catalogue(self):
        pass

    @abstractmethod
    def Emprunt(self):
        pass

    @abstractmethod
    def Retourne(self):
        pass

class Livre(Document):

    def Catalogue(self):
        return f"{self.titre} | {self.auteur} | {self.description} | {self.disponiblite}"

    def Emprunt(self):
        """ Gere les emprunts de livre"""
        if self.disponiblite:
            self.disponiblite = False
            print("Emprunt bien passe !")

    # @disponiblite.setter
    def Retourne(self):
        """ Gere les retours apres emprunts de livre"""
        if self.disponiblite == False:
            self.disponiblite = True
            print("Livre bien rendu Merci!")

    def __str__(self):
        return f"{self.titre} | {self.auteur} | {self.categorie} | {self.disponiblite}"


class Magazine(Document):

    def Catalogue(self):
        return f"{self.titre} | {self.auteur} | {self.categorie} | {self.disponiblite}"
    
    def Emprunt(self):
        if self.disponiblite:
            self.disponiblite = False
            print("Emprunt bien passe !")

    def Retourne(self):
        if self.disponiblite == False:
            self.disponiblite = True
            print("Magazine bien rendu Merci!")


class Adherents:
    def __init__(self,nom):
        self.nom = nom
        self.liste_emprunt = []


    def Emprunter_Livre(self, titre, auteur, categorie):
        print("1. Emprunt livre ")
        print("2. Emprunt magazine ")
        choix =int(input("Choix menu "))
        if choix == 1:
            titre = input("Titre : ")
            auteur = input("Auteur : ")
            livre = Livre(titre, auteur, categorie)
            if livre.disponiblite:
                livre.Emprunt()
                self.liste_emprunt.append(livre)
            else:
                print("Le livre n'est pas disponible")
            # else:
            #     print("Aucun livre trouve !")

        elif choix == 2:
            magazine = Magazine(titre, auteur, categorie)
            if magazine.disponiblite:
                magazine.Emprunt()
                self.liste_emprunt.append(magazine)
            else:
                print("Le livre n'est pas disponible")
        else:
            print("oups erreurs !")

    def Liste_Des_emprunts(self):
        for emprunt in self.liste_emprunt:
            print(emprunt)

    def Retouner_livre(self,titre, auteur, categorie):
        print("1. Emprunt livre ")
        print("2. Emprunt magazine ")
        choix =int(input("Choix menu "))
        if choix == 1:
            livre = Livre(titre, auteur, categorie)
            if livre.disponiblite:
                livre.Retourne()
                self.liste_emprunt.append(livre)
            else:
                print("Aucun livre trouve !")
        elif choix == 2:
            if livre.disponiblite:
                magizine = Magazine(titre, auteur, categorie)
                self.liste_emprunt.append(magizine)
            else:
                print("Aucune magazine trouvee!")



class GestionnaireBiblitheque:
    def __init__(self):
        self.liste_livre = []
        self.objet_livre = Livre()

        self.liste_adherent = []
        self.ojet_adherent = Adherents()

    
    def ajouter_livre(self,titre, auteur,categorie):
        objet_livre = Livre(titre ,auteur,categorie)
        try:
            self.liste_livre.append(objet_livre)
            print(f"Livre ajoute avec succes !")
        except Exception as  e:
            print(e)

    def Liste_livre(self):
        if self.liste_livre == []:
           print("Aucun(e) ") 
        else:
            for livre in self.liste_livre:
                print(f"Livre {livre}")

    def Inscription_adherennt(self,nom):
        objet_aherent = Adherents(nom)
        self.liste_adherent.append(objet_aherent)
        print(f" {objet_aherent.nom} ajoute(e) dans la liste des adherents")
 
    def Liste_Des_Adherants(self):
        if self.liste_adherent == []:
           print("Aucun(e) ") 
        else:
            for adherent in self.liste_adherent:
                print("\nListes des adherents")
                print(adherent)


class menu:
    def __init__(self):
        self.gestion = GestionnaireBiblitheque()

    def lancer(self):
        while True:
            print("\n Bienvenu dans votre bibliotheque")
            print("1.Ajouter un livre")
            print("2.Ajouter un membre ")
            print("3.Listes Livres")  
            print("4.Listes des aherents")
            print("5.Emprunter (livre/magazine)")
            print("6.Retouner (livre /magazine)")
            print("7.Quitter")
            choix = int(input(" Menu : "))

            match choix:
                case 1:
                    titre =input("Titre : ")
                    auteur = input("Auteur : ")
                    categorie = input("Categorie : ")
                    self.gestion.ajouter_livre( titre, auteur, categorie)

                case 2:
                    nom = input("Nom : ")
                    self.gestion.Inscription_adherennt(nom)
                case 3:
                    self.gestion.Liste_livre()
                case 4:
                    self.gestion.Liste_Des_Adherants()
                case 5:
                    titre = input("Titre : ")
                    auteur = input("Auteur : ")
                    self.gestion.ojet_adherent.Emprunter_Livre(titre, auteur, categorie= None)
            # break

menu =menu()
menu.lancer()