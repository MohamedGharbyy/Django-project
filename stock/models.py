from django.db import models

class Fournisseur(models.Model):
    nom = models.CharField(max_length=100)
    contact = models.CharField(max_length=100)
    adresse = models.TextField(blank=True)

    def __str__(self):
        return self.nom

class Produit(models.Model):
    nom = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    prix = models.DecimalField(max_digits=10, decimal_places=3)
    quantite = models.IntegerField(default=0)
    fournisseur = models.ForeignKey(Fournisseur, on_delete=models.CASCADE, related_name='produits')

    def __str__(self):
        return f"{self.nom} ({self.fournisseur.nom})"