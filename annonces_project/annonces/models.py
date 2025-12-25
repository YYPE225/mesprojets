from django.db import models
from django.contrib.auth.models import User


class Annonce(models.Model):
    titre = models.CharField(max_length=200)
    description = models.TextField()
    date_creation = models.DateTimeField(auto_now_add=True)
    auteur = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='annonces'
    )

    def __str__(self):
        return self.titre
