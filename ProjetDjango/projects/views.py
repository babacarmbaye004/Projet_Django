from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages
from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Project, ProjectMember
from .serializers import ProjectSerializer, ProjectMemberSerializer
from .permissions import IsProjectOwner


# ===== VUES API (DRF) =====

class ProjectViewSet(viewsets.ModelViewSet):
    serializer_class   = ProjectSerializer
    permission_classes = [permissions.IsAuthenticated, IsProjectOwner]

    def get_queryset(self):
        user = self.request.user
        return (
            Project.objects.filter(owner=user) |
            Project.objects.filter(members__user=user)
        ).distinct()

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)

    @action(detail=True, methods=['post'], url_path='add_member')
    def add_member(self, request, pk=None):
        project = self.get_object()

        if project.owner != request.user:
            return Response(
                {"error": "Seul le owner peut ajouter des membres."},
                status=status.HTTP_403_FORBIDDEN
            )

        username = request.data.get('username')
        try:
            user = User.objects.get(username=username)
        except User.DoesNotExist:
            return Response(
                {"error": f"Utilisateur '{username}' introuvable."},
                status=status.HTTP_404_NOT_FOUND
            )

        if ProjectMember.objects.filter(project=project, user=user).exists():
            return Response(
                {"error": "Cet utilisateur est déjà membre."},
                status=status.HTTP_400_BAD_REQUEST
            )

        member = ProjectMember.objects.create(project=project, user=user)
        return Response(
            ProjectMemberSerializer(member).data,
            status=status.HTTP_201_CREATED
        )

    @action(detail=True, methods=['delete'], url_path='remove_member')
    def remove_member(self, request, pk=None):
        project = self.get_object()

        if project.owner != request.user:
            return Response(
                {"error": "Seul le owner peut retirer des membres."},
                status=status.HTTP_403_FORBIDDEN
            )

        username = request.data.get('username')
        try:
            user   = User.objects.get(username=username)
            member = ProjectMember.objects.get(project=project, user=user)
            member.delete()
            return Response(
                {"message": f"'{username}' retiré du projet."},
                status=status.HTTP_200_OK
            )
        except (User.DoesNotExist, ProjectMember.DoesNotExist):
            return Response(
                {"error": "Membre introuvable."},
                status=status.HTTP_404_NOT_FOUND
            )


# ===== VUES TEMPLATES =====

@login_required
def dashboard_view(request):
    user = request.user
    projects = (
        Project.objects.filter(owner=user) |
        Project.objects.filter(members__user=user)
    ).distinct()

    # 'projects/dashboard.html' → cherche dans projects/templates/projects/dashboard.html
    return render(request, 'projects/dashboard.html', {
        'projects': projects
    })


@login_required
def project_create_view(request):
    if request.method == 'POST':
        name        = request.POST.get('name')
        description = request.POST.get('description', '')
        if name:
            Project.objects.create(
                owner=request.user,
                name=name,
                description=description
            )
            messages.success(request, 'Projet créé avec succès !')
            return redirect('dashboard')

    # 'projects/project_form.html' → cherche dans projects/templates/projects/project_form.html
    return render(request, 'projects/project_form.html')


@login_required
def project_detail_view(request, pk):
    project = get_object_or_404(Project, pk=pk)
    tasks   = project.tasks.all()

    status_filter = request.GET.get('status')
    if status_filter:
        tasks = tasks.filter(status=status_filter)

    # 'projects/project_detail.html' → cherche dans projects/templates/projects/project_detail.html
    return render(request, 'projects/project_detail.html', {
        'project': project,
        'tasks':   tasks,
    })