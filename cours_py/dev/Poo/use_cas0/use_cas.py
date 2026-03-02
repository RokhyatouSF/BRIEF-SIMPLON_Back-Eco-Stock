# creation de la classe apprenant
class apprenants:
    # creation de la constructeur
    def __init__(self, prenom,filiere):
        self.prenom = prenom
        self.filiere = filiere

    def presentation(self):
        print(f"Je me nomme {self.prenom} je suis etudiant a la filiere {self.filiere}")
