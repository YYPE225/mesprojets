from django.shortcuts import render, get_object_or_404
from .models import Annonce


def liste_annonces(request):
    annonces = Annonce.objects.all().order_by('-date_creation')
    return render(request, 'annonces/liste.html', {'annonces': annonces})


def detail_annonce(request, id):
    annonce = get_object_or_404(Annonce, id=id)
    return render(request, 'annonces/detail.html', {'annonce': annonce})
