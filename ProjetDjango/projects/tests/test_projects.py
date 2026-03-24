import pytest
from rest_framework import status
from projects.models import Project

@pytest.mark.django_db
def test_create_project(api_client, professor_user):
    api_client.force_authenticate(user=professor_user)
    url = '/api/projects/'
    data = {
        'name': 'Test Project',
        'description': 'A test project description'
    }
    response = api_client.post(url, data)
    assert response.status_code == status.HTTP_201_CREATED
    assert Project.objects.filter(name='Test Project').exists()
    assert response.data['owner']['id'] == professor_user.id

@pytest.mark.django_db
def test_add_member(api_client, professor_user, student_user):
    project = Project.objects.create(name='Project X', owner=professor_user)
    api_client.force_authenticate(user=professor_user)
    
    url = f'/api/projects/{project.id}/add_member/'
    data = {'username': student_user.username}
    response = api_client.post(url, data)
    
    assert response.status_code == status.HTTP_201_CREATED
    assert project.members.filter(user=student_user).exists()
