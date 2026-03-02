list_A=[]
for i in range(3):
    for nombre1 in range(3):
        nombre1= int(input("remplis la listeA "))
        list_A.append(nombre1)
    print(list_A)  
     
    list_B=[]
    for nombre2 in range(3):
        nombre2= int(input("remplis la listeB "))
        list_B.append(nombre2)
    print(list_B)  
    break  
list_C = list_A + list_B
print(f"listC {list_C}")
