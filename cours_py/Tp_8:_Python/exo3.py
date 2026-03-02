list_A=[]

for i in range(10):
    for nombre1 in range(10):
        nombre1= int(input("remplis la liste avec des valeurs "))
        list_A.append(nombre1)
        print(f"la liste initiale: {list_A}")
        
        list_b=[nombre1 for nombre1 in list_A if nombre1 >= 0]
        print(f"la liste filtrer: {list_b}")
            
    break
    