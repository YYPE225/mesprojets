from django.shortcuts import render, get_object_or_404
from .models import Annonce
from django.contrib.auth.decorators import login_required
from .forms import AnnonceForm
from django.shortcuts import redirect
from django.http import HttpResponseForbidden


def liste_annonces(request):
    annonces = Annonce.objects.all().order_by('-date_creation')
    return render(request, 'annonces/liste.html', {'annonces': annonces})


def detail_annonce(request, id):
    annonce = get_object_or_404(Annonce, id=id)
    return render(request, 'annonces/detail.html', {'annonce': annonce})


@login_required
def creer_annonce(request):
    if request.method == 'POST':
        form = AnnonceForm(request.POST)
        if form.is_valid():
            annonce = form.save(commit=False)
            annonce.auteur = request.user
            annonce.save()
            return redirect('annonces:liste')
    else:
        form = AnnonceForm()
    return render(request, 'annonces/creer.html', {'form': form})


@login_required
def modifier_annonce(request, id):
    annonce = get_object_or_404(Annonce, id=id)

    if annonce.auteur != request.user:
        return HttpResponseForbidden("Accès interdit")

    if request.method == 'POST':
        form = AnnonceForm(request.POST, instance=annonce)
        if form.is_valid():
            form.save()
            return redirect('annonces:detail', id=annonce.id)
    else:
        form = AnnonceForm(instance=annonce)

    return render(request, 'annonces/modifier.html', {
        'form': form,
        'annonce': annonce
    })


@login_required
def supprimer_annonce(request, id):
    annonce = get_object_or_404(Annonce, id=id)

    if annonce.auteur != request.user:
        return HttpResponseForbidden("Accès interdit")

    if request.method == 'POST':
        annonce.delete()
        return redirect('annonces:liste')

    return render(request, 'annonces/supprimer.html', {'annonce': annonce})
