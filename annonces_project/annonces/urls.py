from django.urls import path
from . import views

app_name = 'annonces'

urlpatterns = [
    path('', views.liste_annonces, name='liste'),
    path('<int:id>/', views.detail_annonce, name='detail'),
]
