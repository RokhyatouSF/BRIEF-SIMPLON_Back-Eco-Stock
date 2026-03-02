#https://github.com/SouleymaneBa88/atelier12.git

import mysql.connector
connection = mysql.connector.connect(
        host='localhost',
        user='pythonuser',
        password='Python@123',
        database='pointage_apprenants',
    )


if connection.is_connected():
    print("Connected to mysql database")
    

#menu choix
def afficher_menu():
    print("\n --Gestion de pointage--")
    print("1. Ajouter d'apprenant")
    print("2. Marquer la presence")
    print("3. Liste des apprenants presents")
    print("4. Rechercher un apprenant")
    print("5. Quitter")

# ajouter un apprenant
def add_apprenant():
    print("Ajouter un apprenant : ")
    cursor = connection.cursor()

    nom = input("Veuillez saisir le nom : ")
    prenom = input("Veuillez saisir le prénom : ")
    mail = input("Veuillez saisir le mail : ")
    promo = input("Veuillez saisir la promo : ")

    query = "INSERT INTO apprenants (nom, prenom,  mail, promo) VALUES (%s,%s,%s,%s)"
    cursor.execute(query, (nom, prenom, mail, promo))
    connection.commit()
    cursor.close()

#marquer la presence
def pointer():
    print("marquer la presence d'un apprenant : ")
    cursor = connection.cursor()
    ine = input(" ine apprenant : ")
    presence = input("marque sa presence (present/absent) : ")
    query = """
      update apprenants 
      set presence = %s
      where ine = %s
      """
    cursor.execute(query, (presence, ine))
    connection.commit()
    cursor.close()

    #   afficher la liste des apprenants presents
def listePresences():
    cursor = connection.cursor()
    query = """
            select * from apprenants
            where presence = 'present'
        """
    cursor.execute(query)
    resultat =cursor.fetchall()
    print("Liste des apprenants presnts :")
    for apprenant in resultat:
        print(apprenant)

    cursor.close()
    return resultat

def rechercheApprenants():
    print("\n Recherche  ")
    cursor = connection.cursor()
    recherches =  input("Recherche (apprenant) avec son ine ou mail : ")
    query ="""
        select * from apprenants
        where ine = %s or mail = %s
        """
    cursor.execute(query, (recherches, recherches))
    resultat = cursor.fetchall()
    if resultat:
        for ine,nom,prenom,presence, mail, promo in resultat:
            print(f"{ine} - {nom} - {prenom} | {presence} | {mail} | {promo}")
    else:
        print("aucun !")
        cursor.close()


# menu principal
while True:
    afficher_menu()
    while True:
        try:
            choix=int(input("Veuillez choisir un nombre entre 1 et 6 : "))
            if 1 <= choix <=5:
                break
            else:
                print("incorrect! choisi bien")
        except ValueError:
            print("Invalid! Veuillez resaisir correctement")

    if choix == 1:
        add_apprenant()
    elif choix == 2:
        pointer()
    elif choix == 3:
        listePresences()
    elif choix == 4:
        rechercheApprenants()
    elif choix == 5:
        print("Au revoir")
        break
connection.close()
