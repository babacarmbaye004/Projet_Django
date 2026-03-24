from django.db import models
from django.contrib.auth.models import User


class Project(models.Model):

    # ForeignKey = un projet a UN owner, un user peut avoir PLUSIEURS projets
    owner = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='owned_projects'
    )
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True, default='')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name


class ProjectMember(models.Model):

    MEMBER = 'MEMBER'
    ADMIN = 'ADMIN'
    ROLE_CHOICES = [
        (MEMBER, 'Membre'),
        (ADMIN, 'Admin'),
    ]

    project = models.ForeignKey(
        Project,
        on_delete=models.CASCADE,
        related_name='members'
    )
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='project_memberships'
    )
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default=MEMBER)
    joined_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        # Un user ne peut pas être membre deux fois du même projet
        unique_together = ('project', 'user')

    def __str__(self):
        return f"{self.user.username} → {self.project.name}"

