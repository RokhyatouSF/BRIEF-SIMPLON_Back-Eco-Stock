from django import forms 
from .models import Commentaire


class Commentform(forms.ModelForm):
    class Meta:
        model = Commentaire
        fields = ['message'] 