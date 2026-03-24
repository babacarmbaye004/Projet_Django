import pytest
from django.urls import reverse
from rest_framework import status

@pytest.mark.django_db
def test_user_registration(api_client):
    url = '/api/auth/register/'
    data = {
        'username': 'new_user',
        'email': 'new@esmt.sn',
        'password': 'password123',
        'role': 'PROF'
    }
    response = api_client.post(url, data)
    assert response.status_code == status.HTTP_201_CREATED
    assert response.data['username'] == 'new_user'
    
    # Vérifier le rôle en base car le serializer de base ne renvoie pas forcément le profil imbriqué
    from django.contrib.auth.models import User
    user = User.objects.get(username='new_user')
    assert user.profile.role == 'PROF'

@pytest.mark.django_db
def test_get_current_user(api_client, professor_user):
    api_client.force_authenticate(user=professor_user)
    url = '/api/auth/me/'
    response = api_client.get(url)
    assert response.status_code == status.HTTP_200_OK
    assert response.data['username'] == professor_user.username
    assert response.data['profile']['role'] == 'PROF'
