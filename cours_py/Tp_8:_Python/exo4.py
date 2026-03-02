listDepart=[]
for i in range(8):
    for nombre in range(8):
        nombre= float(input("Veuiller des nombres pour remplir la liste  "))
        listDepart.append(nombre)
    listA=[nombre for nombre in listDepart if nombre % 2 == 0]
    print(f"la liste des nombres pairs sont {listA}")

    listB=[nombre for nombre in listDepart if nombre % 2 != 0]
    print(f"la liste des nombres impairs sont {listB}")
    break
