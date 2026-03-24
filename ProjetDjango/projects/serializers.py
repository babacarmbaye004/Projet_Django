from rest_framework import serializers
from .models import Project, ProjectMember
from accounts.serializers import UserSerializer


class ProjectMemberSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)

    class Meta:
        model = ProjectMember
        fields = ['id', 'user', 'role', 'joined_at']


class ProjectSerializer(serializers.ModelSerializer):
    # owner en lecture seule — assigné automatiquement
    owner = UserSerializer(read_only=True)
    # Afficher les membres dans le détail du projet
    members = ProjectMemberSerializer(many=True, read_only=True)
    # Compter les tâches du projet
    tasks_count = serializers.SerializerMethodField()

    class Meta:
        model = Project
        fields = [
            'id', 'name', 'description',
            'owner', 'members', 'tasks_count',
            'created_at', 'updated_at'
        ]

    def get_tasks_count(self, obj):
        return obj.tasks.count()