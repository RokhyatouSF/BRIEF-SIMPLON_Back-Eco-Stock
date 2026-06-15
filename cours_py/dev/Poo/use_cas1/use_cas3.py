class vehicule:
    def __init__(self,marque,modele):
        self.marque = marque
        self.modele = modele
    
    def demarrer(self):
        pass


class moto(vehicule):
    def __init__(self, marque, modele ,est_bequille_levee = False):
        super().__init__(marque, modele)
        self.est_bequille_levee = est_bequille_levee

    def lever_bequille(self):
        if not self.est_bequille_levee:
            self.est_bequille_levee = True

    def demarrer(self):
        if self.est_bequille_levee:
            print("Vroom Vroom!")
        else:
            print("le moto ne demarre pas")

moto = moto('Ymaha', 'TMax', True)
moto.demarrer()

moto.lever_bequille()
moto.demarrer()
        