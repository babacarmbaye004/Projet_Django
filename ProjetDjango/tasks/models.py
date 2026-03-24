from django.db import models
from django.contrib.auth.models import User
from projects.models import Project



class Task(models.Model):

    # Les 3 statuts possibles d'une tâche
    TODO = 'TODO'
    IN_PROGRESS = 'IN_PROGRESS'
    DONE = 'DONE'
    STATUS_CHOICES = [
        (TODO, 'À faire'),
        (IN_PROGRESS, 'En cours'),
        (DONE, 'Terminé'),
    ]

    project = models.ForeignKey(
        Project,
        on_delete=models.CASCADE,
        related_name='tasks'
    )
    assigned_to = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,  # Si user supprimé, tâche reste mais sans assigné
        null=True,
        blank=True,
        related_name='assigned_tasks'
    )
    title = models.CharField(max_length=300)
    description = models.TextField(blank=True, default='')
    status = models.CharField(
        max_length=15,
        choices=STATUS_CHOICES,
        default=TODO
    )
    deadline = models.DateField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    completed_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"{self.title} [{self.get_status_display()}]"