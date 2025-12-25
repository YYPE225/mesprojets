from django.urls import path
from . import views

app_name = 'annonces'

urlpatterns = [
    path('', views.liste_annonces, name='liste'),
    path('<int:id>/', views.detail_annonce, name='detail'),
    path('creer/', views.creer_annonce, name='creer'),
    path('<int:id>/modifier/', views.modifier_annonce, name='modifier'),
    path('<int:id>/supprimer/', views.supprimer_annonce, name='supprimer'),

]
