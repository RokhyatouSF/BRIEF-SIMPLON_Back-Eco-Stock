from django.urls import path
from . import views

urlpatterns = [
    path('',views.eleves,name="eleve"),
    path('cours/',views.cours,name="study"),
    path('note/',views.note,name="note")
]
