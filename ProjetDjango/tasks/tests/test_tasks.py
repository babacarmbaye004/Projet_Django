import pytest
from rest_framework import status
from tasks.models import Task
from projects.models import Project

@pytest.fixture
def project(professor_user):
    return Project.objects.create(name='Task Project', owner=professor_user)

@pytest.mark.django_db
def test_create_task(api_client, professor_user, project, student_user):
    # L'assigné doit être membre du projet
    project.members.create(user=student_user)
    
    api_client.force_authenticate(user=professor_user)
    url = f'/api/tasks/'
    data = {
        'project': project.id,
        'title': 'Test Task',
        'status': 'TODO',
        'assigned_to': student_user.id
    }
    response = api_client.post(url, data)
    assert response.status_code == status.HTTP_201_CREATED
    assert Task.objects.filter(title='Test Task').exists()

@pytest.mark.django_db
def test_student_cannot_assign_professor(api_client, student_user, professor_user, project):
    # Ajouter l'étudiant comme membre du projet
    project.members.create(user=student_user)
    
    api_client.force_authenticate(user=student_user)
    url = f'/api/tasks/'
    data = {
        'project': project.id,
        'title': 'Illegal Task',
        'assigned_to': professor_user.id # Interdit
    }
    response = api_client.post(url, data)
    # Dans le serializer, nous avons validé qu'un étudiant ne peut pas assigner un prof
    assert response.status_code == status.HTTP_400_BAD_REQUEST
    assert 'assigned_to' in response.data
