from rest_framework.permissions import BasePermission, SAFE_METHODS


class IsProjectOwner(BasePermission):
    """
    Lecture (GET) → tout membre du projet peut accéder
    Écriture (PUT, DELETE) → seulement le owner
    """
    def has_object_permission(self, request, view, obj):
        # SAFE_METHODS = ('GET', 'HEAD', 'OPTIONS')
        # Lecture autorisée pour tout le monde
        if request.method in SAFE_METHODS:
            return True
        # Écriture uniquement pour le owner
        return obj.owner == request.user


class IsProjectMember(BasePermission):
    """
    Vérifie que l'utilisateur est membre du projet
    """
    def has_object_permission(self, request, view, obj):
        if obj.owner == request.user:
            return True
        return obj.members.filter(user=request.user).exists()