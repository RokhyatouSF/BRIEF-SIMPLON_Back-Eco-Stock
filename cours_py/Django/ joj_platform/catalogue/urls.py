from django.urls import path
from . import views

urlpatterns = [
    path('Liste/', views.liste_site, name= "liste_site"),
]