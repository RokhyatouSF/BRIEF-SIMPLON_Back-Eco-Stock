from abc import ABC, abstractmethod


class ModePaiment(ABC):
    """ la class abstraite  """
    @abstractmethod
    def Payement(self):
        pass

    


class client(ModePaiment):
    def __init__(self, nom, solde = 0):
        self.nom = nom
        self._solde = solde

    def consulter_solde(self):
        return self._solde
    
    def alimenter_solde(self,montant):
        if montant >0:
            self._solde += montant
            print(f"Votre solde est alimenter de {montant}\n solde actuel est {self._solde}")
        else:
            print("Oups erreur veullez bien ajouter 1 ou plus")

    def Payement(self):
        print("Avce suces")

class transaction(ModePaiment):
    def __init__(self,client):
        self.client = client

    def effectuer_transaction(self,montant):
        if montant <= 0:
            print("Montant invalide !")
            return
        
        if self.client.consulter_solde()>= montant:
            self.client._solde -= montant 
            print(f"Transaction reussit avec succes !")

    def Payement(self):
        print("Reussit")

client1 = client("Jules", 10000)
print(client1.consulter_solde(), client1.nom)

paimeent = transaction(client1)
paimeent.effectuer_transaction(3000)
print(client1.consulter_solde(), client1.nom)
