from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages
from .models import Task
from .serializers import TaskSerializer
from .filters import TaskFilter
from .permissions import IsAssignedUserOrProjectOwner
from .stat_models import Statistique, Prime
from .stat_serializers import StatistiqueSerializer, PrimeSerializer
from .services import compute_stats_for_user, evaluate_prime
from projects.models import Project, ProjectMember
from accounts.models import Profile


# ===== API TÂCHES =====

class TaskViewSet(viewsets.ModelViewSet):
    serializer_class   = TaskSerializer
    permission_classes = [permissions.IsAuthenticated, IsAssignedUserOrProjectOwner]
    filter_backends    = [DjangoFilterBackend]
    filterset_class    = TaskFilter

    def get_queryset(self):
        user = self.request.user
        user_projects = (
            Project.objects.filter(owner=user) |
            Project.objects.filter(members__user=user)
        ).distinct()
        return Task.objects.filter(
            project__in=user_projects
        ).select_related('project', 'assigned_to')


# ===== API STATISTIQUES =====

class StatistiqueViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class   = StatistiqueSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Statistique.objects.filter(
            user=self.request.user
        ).order_by('-year', 'period_type')

    @action(detail=False, methods=['post'], url_path='compute')
    def compute(self, request):
        year    = request.data.get('year', 2026)
        quarter = request.data.get('quarter', None)
        stat    = compute_stats_for_user(request.user, year, quarter)
        return Response(
            StatistiqueSerializer(stat).data,
            status=status.HTTP_200_OK
        )


# ===== API PRIMES =====

class PrimeViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class   = PrimeSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Prime.objects.filter(
            user=self.request.user
        ).order_by('-year')

    @action(detail=False, methods=['post'], url_path='evaluate')
    def evaluate(self, request):
        year   = request.data.get('year', 2026)
        amount = evaluate_prime(request.user, year)
        return Response({
            'username': request.user.username,
            'year'    : year,
            'prime'   : amount,
            'message' : f"Prime calculée : {amount} FCFA"
        })


# ===== TEMPLATES TÂCHES =====

@login_required
def task_create_view(request, project_id):
    project = get_object_or_404(Project, pk=project_id)

    if project.owner != request.user:
        messages.error(request, "Seul le owner peut créer des tâches.")
        return redirect('project_detail', pk=project_id)

    if request.method == 'POST':
        title       = request.POST.get('title')
        description = request.POST.get('description', '')
        status_val  = request.POST.get('status', 'TODO')
        deadline    = request.POST.get('deadline') or None
        assigned_id = request.POST.get('assigned_to')

        assigned_user = None
        if assigned_id:
            try:
                assigned_user  = User.objects.get(pk=assigned_id)
                requester_role = request.user.profile.role
                assignee_role  = assigned_user.profile.role

                if requester_role == Profile.ETUDIANT and assignee_role == Profile.PROFESSEUR:
                    return render(request, 'tasks/task_form.html', {
                        'project': project,
                        'error'  : "Un étudiant ne peut pas assigner un professeur à une tâche."
                    })
            except User.DoesNotExist:
                assigned_user = None

        Task.objects.create(
            project     = project,
            title       = title,
            description = description,
            status      = status_val,
            deadline    = deadline,
            assigned_to = assigned_user,
        )
        messages.success(request, 'Tâche créée avec succès !')
        return redirect('project_detail', pk=project_id)

    return render(request, 'tasks/task_form.html', {'project': project})


@login_required
def task_edit_view(request, task_id):
    task    = get_object_or_404(Task, pk=task_id)
    project = task.project

    if project.owner != request.user and task.assigned_to != request.user:
        messages.error(request, "Vous n'avez pas la permission de modifier cette tâche.")
        return redirect('project_detail', pk=project.id)

    if request.method == 'POST':
        task.title       = request.POST.get('title', task.title)
        task.description = request.POST.get('description', task.description)
        task.status      = request.POST.get('status', task.status)
        task.deadline    = request.POST.get('deadline') or task.deadline

        assigned_id = request.POST.get('assigned_to')
        if assigned_id:
            try:
                assigned_user  = User.objects.get(pk=assigned_id)
                requester_role = request.user.profile.role
                assignee_role  = assigned_user.profile.role

                if requester_role == Profile.ETUDIANT and assignee_role == Profile.PROFESSEUR:
                    return render(request, 'tasks/task_form.html', {
                        'project': project,
                        'task'   : task,
                        'error'  : "Un étudiant ne peut pas assigner un professeur."
                    })
                task.assigned_to = assigned_user
            except User.DoesNotExist:
                pass

        task.save()
        messages.success(request, 'Tâche modifiée avec succès !')
        return redirect('project_detail', pk=project.id)

    return render(request, 'tasks/task_form.html', {
        'project': project,
        'task'   : task
    })