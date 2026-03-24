from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Task
from accounts.models import Profile


class TaskSerializer(serializers.ModelSerializer):

    # Afficher le username de l'assigné en lecture
    assigned_to_username = serializers.SerializerMethodField()

    class Meta:
        model = Task
        fields = [
            'id', 'project', 'assigned_to', 'assigned_to_username',
            'title', 'description', 'status', 'deadline',
            'created_at', 'completed_at',
        ]
        # Ces champs sont gérés automatiquement
        read_only_fields = ['created_at', 'completed_at']

    def get_assigned_to_username(self, obj):
        if obj.assigned_to:
            return obj.assigned_to.username
        return None

    def validate_assigned_to(self, value):
        """
        Règle métier critique :
        Un étudiant NE PEUT PAS assigner un professeur à une tâche.
        """
        # Récupérer l'utilisateur qui fait la requête
        request = self.context.get('request')
        if not request:
            return value

        requester = request.user

        # Récupérer le rôle du demandeur
        try:
            requester_role = requester.profile.role
        except Profile.DoesNotExist:
            return value

        # Récupérer le rôle de la personne qu'on veut assigner
        try:
            assignee_role = value.profile.role
        except Profile.DoesNotExist:
            return value

        # La règle : ETUDIANT ne peut pas assigner un PROF
        if requester_role == Profile.ETUDIANT and assignee_role == Profile.PROFESSEUR:
            raise serializers.ValidationError(
                "Un étudiant ne peut pas assigner un professeur à une tâche."
            )

        return value

    def validate(self, data):
        """
        Validation globale — vérifier que assigned_to
        est bien membre du projet.
        """
        project = data.get('project')
        assigned_to = data.get('assigned_to')

        if project and assigned_to:
            # Vérifier que l'assigné est membre du projet
            is_owner = project.owner == assigned_to
            is_member = project.members.filter(user=assigned_to).exists()

            if not is_owner and not is_member:
                raise serializers.ValidationError(
                    "L'utilisateur assigné doit être membre du projet."
                )

        return data