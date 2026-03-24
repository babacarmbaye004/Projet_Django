from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages
from rest_framework import generics, permissions
from rest_framework.response import Response
from rest_framework.views import APIView
from .serializers import RegisterSerializer, UserSerializer
from .models import Profile


# ===== VUES API (DRF) =====

class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]


class UserMeView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        serializer = UserSerializer(request.user)
        return Response(serializer.data)

    def patch(self, request):
        serializer = UserSerializer(
            request.user,
            data=request.data,
            partial=True
        )
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=400)


# ===== VUES TEMPLATES =====

def login_view(request):
    # Si déjà connecté → rediriger vers dashboard
    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('dashboard')
        else:
            messages.error(request, 'Identifiants incorrects.')

    # 'accounts/login.html' → cherche dans accounts/templates/accounts/login.html
    return render(request, 'accounts/login.html')


def register_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':
        username = request.POST.get('username')
        email    = request.POST.get('email', '')
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')
        role      = request.POST.get('role', 'ETU')

        if password1 != password2:
            messages.error(request, 'Les mots de passe ne correspondent pas.')
        elif User.objects.filter(username=username).exists():
            messages.error(request, "Ce nom d'utilisateur existe déjà.")
        else:
            user = User.objects.create_user(
                username=username,
                email=email,
                password=password1
            )
            # Mettre à jour le rôle du Profile créé par le signal
            user.profile.role = role
            user.profile.save()
            login(request, user)
            messages.success(request, 'Compte créé avec succès !')
            return redirect('dashboard')

    # 'accounts/register.html' → cherche dans accounts/templates/accounts/register.html
    return render(request, 'accounts/register.html')


def logout_view(request):
    logout(request)
    return redirect('login')


@login_required
def profile_view(request):
    if request.method == 'POST':
        user = request.user

        user.username = request.POST.get('username', user.username)
        user.email    = request.POST.get('email', user.email)
        user.save()

        profile     = user.profile
        profile.bio = request.POST.get('bio', profile.bio)
        if request.FILES.get('avatar'):
            profile.avatar = request.FILES['avatar']
        profile.save()

        new_password = request.POST.get('password')
        if new_password:
            user.set_password(new_password)
            user.save()
            login(request, user)

        messages.success(request, 'Profil mis à jour !')
        return redirect('profile')

    # 'accounts/profile.html' → cherche dans accounts/templates/accounts/profile.html
    return render(request, 'accounts/profile.html')