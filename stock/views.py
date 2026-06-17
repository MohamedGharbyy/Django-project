from django.shortcuts import render, redirect, get_object_or_404
from .models import Fournisseur, Produit
from .forms import ProduitForm, FournisseurForm
from django.contrib.auth.decorators import login_required

def page_accueil(request):
    return render(request, 'stock/index.html')

def liste_produits(request):
    produits = Produit.objects.select_related('fournisseur').all()
    return render(request, 'stock/liste_produits.html', {'produits': produits})

@login_required
def ajouter_produit(request):
    if request.method == 'POST':
        form = ProduitForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('liste_produits')
    else:
        form = ProduitForm()
    return render(request, 'stock/ajouter_produit.html', {'form': form})

@login_required
def modifier_produit(request, pk):
    produit = get_object_or_404(Produit, pk=pk)
    if request.method == 'POST':
        form = ProduitForm(request.POST, instance=produit)
        if form.is_valid():
            form.save()
            return redirect('liste_produits')
    else:
        form = ProduitForm(instance=produit)
    return render(request, 'stock/modifier_produit.html', {'form': form, 'produit': produit})

@login_required
def supprimer_produit(request, pk):
    produit = get_object_or_404(Produit, pk=pk)
    if request.method == 'POST':
        produit.delete()
        return redirect('liste_produits')
    return render(request, 'stock/supprimer_produit.html', {'produit': produit})

def liste_fournisseurs(request):
    fournisseurs = Fournisseur.objects.all()
    return render(request, 'stock/fournisseur_liste.html', {'fournisseurs': fournisseurs})

@login_required
def ajouter_fournisseur(request):
    if request.method == 'POST':
        form = FournisseurForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('liste_fournisseurs')
    else:
        form = FournisseurForm()
    return render(request, 'stock/fournisseur_form.html', {'form': form, 'action': 'Ajouter'})

@login_required
def modifier_fournisseur(request, pk):
    fournisseur = get_object_or_404(Fournisseur, pk=pk)
    if request.method == 'POST':
        form = FournisseurForm(request.POST, instance=fournisseur)
        if form.is_valid():
            form.save()
            return redirect('liste_fournisseurs')
    else:
        form = FournisseurForm(instance=fournisseur)
    return render(request, 'stock/fournisseur_form.html', {'form': form, 'action': 'Modifier'})

@login_required
def supprimer_fournisseur(request, pk):
    fournisseur = get_object_or_404(Fournisseur, pk=pk)
    if request.method == 'POST':
        fournisseur.delete()
        return redirect('liste_fournisseurs')
    
    produits_lies = fournisseur.produits.all()
    return render(request, 'stock/fournisseur_confirm_delete.html', {
        'fournisseur': fournisseur,
        'produits_lies': produits_lies
    })

