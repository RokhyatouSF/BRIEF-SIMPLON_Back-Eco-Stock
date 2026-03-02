class Livre:
    def __init__(self,titre,auteur,categorie):
        self.titre=titre
        self.auteur=auteur
        self.categorie=categorie
        self.disponible = True
        
    def emprunter(self):
        """ Rendre indisponible le livre """
        if self.disponible:
            self.disponible = False
            print(f'{self.titre} emprunté avec succès')

    def retourner(self):
        """ Rendre disponble le livre à nouveau """
        if self.disponible==False:
            self.disponible=True
            print(f"le livre {self.titre} a été retouné ")
        
    def __str__(self):
        return f"{self.titre} |{self.auteur} | {self.categorie}"
    

class Adherents:
    """ Gestion des membres de la bibliothèque """
    
    def __init__(self, nom_complet):
        self.nom_complet = nom_complet
        self.liste_emprunt =[]
    
    def emprunter_livre(self, livre):
        if livre.disponible:
            livre.emprunter()
            self.liste_emprunt.append(livre)
        else:
            print("Le livre n'est pas disponible")
        
    def __str__(self):
        return f"{self.nom_complet}"


class GestionBibliotheque:
    """ Manager """
    def __init__(self):
        self.liste_livre=[]
        
        self.liste_adherent=[]
        
        
    def ajouter_livre(self,titre,auteur,categorie):
        self.objet_livre=Livre(titre,auteur,categorie)
        self.liste_livre.append(self.objet_livre)
        print(f"Livre : {self.objet_livre.titre} | {self.objet_livre.categorie} ajouté avec succès")
     
    def inscrire_adherent(self,nom) :
        self.objet_adherent=Adherents(nom)
        self.liste_adherent.append(self.objet_adherent)
        print(f"{self.objet_adherent.nom} ajouté(e) dans la liste des adhérents")
         
    


GestionBibliotheque().ajouter_livre("Vol de nuit","Antoine","Litterature")
GestionBibliotheque().inscrire_adherent("Bintou")