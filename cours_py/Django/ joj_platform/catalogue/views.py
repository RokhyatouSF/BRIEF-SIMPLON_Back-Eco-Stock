from django.shortcuts import render
# from django.http import HttpResponse

# Create your views here.

def liste_site(request):
    ListeSites = ['Dakar (Arena)', 'Saly (Beach Volley)', 'Diamniadio (Stade)']
    context = {
        'sites' : ListeSites
    }

    return render(request, 'sites.html',context)