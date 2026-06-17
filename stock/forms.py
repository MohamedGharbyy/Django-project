from django import forms
from .models import Produit, Fournisseur

class ProduitForm(forms.ModelForm):
    class Meta:
        model = Produit
        fields = ['nom', 'description', 'prix', 'quantite', 'fournisseur']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 3}),
        }

class FournisseurForm(forms.ModelForm):
    class Meta:
        model = Fournisseur
        fields = ['nom', 'contact', 'adresse']
        widgets = {
            'adresse': forms.Textarea(attrs={'rows': 2}),
        }