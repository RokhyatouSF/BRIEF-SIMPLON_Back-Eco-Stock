nombre_saisi=2
liste_nombre=[]
for nombre in range(nombre_saisi):
    nombres=input("Veuillez saisir 100 nombres fait attention ")

    while not nombres.isnumeric():
     nombres=input("Veuillez resaisir 100 nombres fait attention ")
    
    liste_nombre.append(nombres)
for nombre in liste_nombre:
   grand=max(liste_nombre)
   petit=min(liste_nombre)
print(f"le grand est {grand}")
print(f"le petit est {petit}")
   