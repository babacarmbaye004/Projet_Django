import django_filters
from .models import Task


class TaskFilter(django_filters.FilterSet):

    # Filtrer par statut exact
    status = django_filters.ChoiceFilter(choices=Task.STATUS_CHOICES)

    # Filtrer par projet
    project = django_filters.NumberFilter(field_name='project__id')

    # Filtrer par utilisateur assigné
    assigned_to = django_filters.NumberFilter(field_name='assigned_to__id')

    # Filtrer les tâches dont la deadline est avant une date
    deadline_before = django_filters.DateFilter(
        field_name='deadline',
        lookup_expr='lte'  # less than or equal
    )

    # Filtrer les tâches dont la deadline est après une date
    deadline_after = django_filters.DateFilter(
        field_name='deadline',
        lookup_expr='gte'  # greater than or equal
    )

    class Meta:
        model = Task
        fields = ['status', 'project', 'assigned_to']