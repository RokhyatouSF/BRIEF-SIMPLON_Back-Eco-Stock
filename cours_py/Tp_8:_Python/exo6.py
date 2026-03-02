# Exercice 6 : Compter les voyelles dans une liste de mots (Boucles Imbriquées) 
voyelles = ["a", "e", "o", "i", "u", "y"]
numero=[0,1,2,3,4,5,6,7,8,9]
for i in range(5):
    motSaisi = str(input("Veuillez saisir un mot : ")).lower()
    compteur = 0
# fistLet = motSaisi[0]
    
# while fistLet != voyelles:
#         motSaisi = str(input("Veuillez resaisir un mot : ")).lower()
#         if fistLet == motSaisi[1]:
#              print("merci")
#         break
    # premier_car= motSaisi[0]
    # while premier_car ==numero:
    #     motSaisi = str(input("Veuillez resaisir un mot : ")).lower()
    #     print(premier_car)
    #     break
for lettre in motSaisi:
        if lettre in voyelles:
            compteur += 1
    
print(f"Le mot '{motSaisi}' contient {compteur} voyelle(s) ")


# for i in range(1,11):
#     for j in range(1,11):
#         s=1*i
#         print(s)
