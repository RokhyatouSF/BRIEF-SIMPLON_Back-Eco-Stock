from django.shortcuts import render

# Create your views here.
def eleves(request):
    context={
        'prenom':'souleymane',
        'nom':'Ba',
        'age': 22,
        'classe':'T'
    }
    return render(request,'eleve.html',context)

def cours(request):
    context = {
        'listCours':['Maths','HG','Philosophie']
    }
    return render(request,'cours.html',context)

def note(request):
    context = {
        'listnote': [
            {'matiere': 'Math', 'note': 12},
            {'matiere': 'HG', 'note': 20},
            {'matiere': 'Philosophie', 'note': 17}
        ]
    }
    return render(request,'note.html',context)