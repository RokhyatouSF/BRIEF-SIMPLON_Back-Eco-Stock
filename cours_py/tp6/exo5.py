notes=[]

for note in range(10):
    noteEleve=float(input("Veuillez saisir vos notes "))
    while noteEleve < 0:
        print("Recommence tu as mal saisi evite les chiffres negatifs")
        noteEleve=float(input("Veuillez resaisir vos notes "))

    notes.append(noteEleve)
    
somme = 0
if noteEleve >= 0:
    moyenne=sum(notes)/len(notes)
    # print(sum(notes))
print(f"la moyenne {moyenne}")