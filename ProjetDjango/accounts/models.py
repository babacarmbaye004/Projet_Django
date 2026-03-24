from django.db import models
from django.contrib.auth.models import User


class Profile(models.Model):

    # Les deux choix de rôle possibles
    ETUDIANT = 'ETU'
    PROFESSEUR = 'PROF'
    ROLE_CHOICES = [
        (ETUDIANT, 'Étudiant'),
        (PROFESSEUR, 'Professeur'),
    ]

    # OneToOneField = chaque User a exactement UN Profile
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE  # Si le User est supprimé, le Profile aussi
    )
    role = models.CharField(
        max_length=4,
        choices=ROLE_CHOICES,
        default=ETUDIANT
    )
    avatar = models.ImageField(
        upload_to='avatars/',
        blank=True,  # Le champ est optionnel
        null=True
    )
    bio = models.TextField(blank=True, default='')

    def __str__(self):
        return f"{self.user.username} ({self.get_role_display()})"