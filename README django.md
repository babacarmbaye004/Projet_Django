# ESMM Tasks - Backend (Django)

Ce projet est la partie Backend de l'application de Gestion des Tâches Collaboratives (ESMT). 
Il utilise Django REST Framework pour fournir une API à l'application Angular.

## Fonctionnalités Clés
- **Authentification JWT** : Inscription, connexion et gestion des profils.
- **Gestion des Projets** : Création de projets et ajout de membres.
- **Gestion des Tâches** : Attribution de tâches avec règles métier (ex: un étudiant ne peut pas assigner un prof).
- **Statistiques & Primes** : Calcul automatique des performances (90% -> 30k, 100% -> 100k) pour les professeurs.

## Installation

1. Accéder au dossier :
   ```bash
   cd ProjetDjango
   ```

2. Créer et activer l'environnement virtuel :
   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # Linux/Mac
   source venv/bin/activate
   ```

3. Installer les dépendances :
   ```bash
   pip install django djangorestframework django-cors-headers djangorestframework-simplejwt pytest-django django-filter
   ```

4. Appliquer les migrations :
   ```bash
   python manage.py migrate
   ```

5. Lancer le serveur :
   ```bash
   python manage.py run_server 0.0.0.0:8000
   ```

## Tests

Les tests sont réalisés avec `pytest`.
Pour lancer la suite de tests (9 tests couvrant Auth, Projets, Tâches et Primes) :
```bash
python -m pytest
```

## Structure
- `accounts/` : Gestion des utilisateurs et profils.
- `projects/` : Gestion des projets et appartenance par membres.
- `tasks/` : Tâches, kanban API et services de calcul de primes.
- `esmt_tasks/` : Configuration globale.
