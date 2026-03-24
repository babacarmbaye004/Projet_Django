from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth.models import User
from .models import Profile


@receiver(post_save, sender=User)
def create_profile_signal(sender, instance, created, **kwargs):
    """
    Déclenché automatiquement après chaque sauvegarde d'un User.
    'created' = True uniquement lors de la CRÉATION (pas les modifications).
    """
    if created:
        # Vérifier qu'un Profile n'existe pas déjà
        # (cas où on crée manuellement via RegisterSerializer)
        if not hasattr(instance, 'profile'):
            Profile.objects.get_or_create(user=instance)