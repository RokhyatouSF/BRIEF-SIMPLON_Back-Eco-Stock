from django.shortcuts import render
# from django.http import HttpResponse
# Create your views here.
def home(request):
    context = {
        'prenom':'Souleymane',
        'age': 22
    }
    # return HttpResponse("<h1>Bonjour , c'est mon site web</h1>")
    return render(request,'base.html',context)