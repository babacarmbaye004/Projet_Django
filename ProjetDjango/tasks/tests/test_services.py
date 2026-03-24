import pytest
from datetime import timedelta
from django.utils import timezone
from tasks.models import Task
from projects.models import Project
from tasks.services import compute_stats_for_user, evaluate_prime

@pytest.mark.django_db
def test_prime_calculation_100k(professor_user, student_user):
    # Note: Seuls les professeurs ont droit à une prime selon le service
    # Utilisons donc professor_user pour le test
    project = Project.objects.create(name='Stats Project', owner=professor_user)
    
    # Assigner une tâche au professeur (ou étudiant, mais evaluate_prime vérifie le rôle)
    Task.objects.create(
        project=project,
        title='Tâche 1',
        assigned_to=professor_user,
        status='DONE',
        deadline=timezone.now() + timedelta(days=1)
    )
    
    # 1 tâche terminée sur 1 = 100% -> Prime de 100k
    year = timezone.now().year
    compute_stats_for_user(professor_user, year)
    amount = evaluate_prime(professor_user, year)
    
    assert amount == 100000

@pytest.mark.django_db
def test_prime_calculation_30k(professor_user):
    project = Project.objects.create(name='Stats Project', owner=professor_user)
    
    # Créer 10 tâches : 9 terminées (90%) -> Prime de 30k
    for i in range(9):
        Task.objects.create(
            project=project,
            title=f'Tâche {i}',
            assigned_to=professor_user,
            status='DONE',
            deadline=timezone.now() + timedelta(days=1)
        )
    Task.objects.create(
        project=project,
        title='Tâche 10',
        assigned_to=professor_user,
        status='TODO',
        deadline=timezone.now() + timedelta(days=1)
    )
    
    year = timezone.now().year
    compute_stats_for_user(professor_user, year)
    amount = evaluate_prime(professor_user, year)
    
    assert amount == 30000
