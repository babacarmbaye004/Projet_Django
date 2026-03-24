from rest_framework.permissions import BasePermission, SAFE_METHODS


class IsAssignedUserOrProjectOwner(BasePermission):
    """
    Règle d'accès sur les tâches :
    - Lecture (GET) → tout membre du projet
    - Modification → uniquement l'utilisateur assigné OU le owner du projet
    """
    def has_object_permission(self, request, view, obj):
        # Lecture autorisée pour tout le monde
        if request.method in SAFE_METHODS:
            return True

        # Le owner du projet peut tout faire
        if obj.project.owner == request.user:
            return True

        # L'utilisateur assigné peut modifier sa tâche
        if obj.assigned_to == request.user:
            return True

        return False