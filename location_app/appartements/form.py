from django import forms
from .models import  Location



class LocationForm(forms.ModelForm):
    class Meta:
        model = Location
        fields = ['nom_locataire', 'date_debut', 'date_fin', 'statut']