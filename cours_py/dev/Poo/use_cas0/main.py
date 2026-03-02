from use_cas import apprenants

#creation de l'objet 1
apprenant1 = apprenants("Moussa", "Developpement web")

#creation de l'objet 2
apprenant2 = apprenants("Fatou", "Data Science")

#cette ligne permet d'afficher le prenom grace a un fonction que j'ai cree
print(f"Le prenom est {apprenant1.prenom}")

#la fonction presentation pour les deux objets qui est dans le fichier use_case
apprenant1.presentation()
apprenant2.presentation()

#modifier le prenom
apprenant1.prenom="Moustapha"

# apres modification j'appelle encore les objets pour voir 
apprenant1.presentation()
apprenant2.presentation()
