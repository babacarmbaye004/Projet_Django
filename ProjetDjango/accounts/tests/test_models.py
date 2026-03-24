import pytest
from django.contrib.auth.models import User
from accounts.models import Profile

@pytest.mark.django_db
def test_profile_signal_creates_profile():
    # Créer un utilisateur
    user = User.objects.create_user(username='test_signal', password='password123')
    
    # Vérifier que le profil a été créé automatiquement par le signal
    assert Profile.objects.filter(user=user).exists()
    assert user.profile is not None
    # Par défaut le rôle doit être ETU (ou celui défini dans le signal/modèle)
    assert user.profile.role == 'ETU'
