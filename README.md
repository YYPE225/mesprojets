# Application de gestion d’annonces — Django

## Description
Application web développée avec Django permettant aux utilisateurs de s’inscrire, se connecter et gérer des annonces.
Chaque utilisateur peut créer, modifier et supprimer uniquement ses propres annonces.

Ce projet a été réalisé dans un objectif d’apprentissage et de démonstration des compétences fondamentales en développement web avec Django.

---

## Fonctionnalités
- Inscription et authentification des utilisateurs
- Création, modification et suppression d’annonces (CRUD)
- Permissions utilisateurs (accès restreint aux annonces personnelles)
- Interface web en HTML/CSS sans framework frontend
- Interface d’administration Django

---

## Technologies utilisées
- Python
- Django
- HTML5
- CSS3
- SQLite (base de données par défaut)

---

## Installation et exécution en local

### 1. Cloner le projet
```bash
git clone https://github.com/YYPE225/mesprojets.git
cd .\projet1

python -m venv venv
venv\Scripts\activate   # Windows
source venv/bin/activate # Linux / macOS

#Créer et activer un environnement virtuel
pip install django

#Installer les dépendances
python manage.py migrate

#Appliquer les migrations
python manage.py createsuperuser

#Créer un superutilisateur
python manage.py runserver

#Lancer le serveur
#Accéder à l’application :

#Site : http://127.0.0.1:8000/

#Admin : http://127.0.0.1:8000/admin/


#annonces_project/
#├── annonces/
#├── users/
#├── templates/
#├── static/
#├── manage.py
#└── README.md

#Compétences démontrées
    #Structure d’un projet Django
    #Modélisation de base de données
    #Authentification et permissions
    #Développement CRUD
    #Templates Django
    #Gestion des fichiers statiques
    #Utilisation de Git et GitHub

##Adapter les éléments suivants
- YYPE225 
- YAPI YAPO PAUL EMMANUEL
- mesprojets