from django.contrib.auth.models import User
from rest_framework import serializers
from .models import Profile


class ProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = Profile
        fields = ['role', 'avatar', 'bio']


class RegisterSerializer(serializers.ModelSerializer):
    # Ce champ n'existe pas sur le modèle User
    # On l'ajoute manuellement pour l'inscription
    password = serializers.CharField(write_only=True, min_length=6)
    role = serializers.ChoiceField(
        choices=Profile.ROLE_CHOICES,
        write_only=True
    )

    class Meta:
        model = User
        fields = ['username', 'email', 'password', 'role']

    def create(self, validated_data):
        # On extrait le role avant de créer le User
        # car User n'a pas de champ "role"
        role = validated_data.pop('role')

        # Créer le User avec le mot de passe hashé
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data.get('email', ''),
            password=validated_data['password']
        )

        # Mettre à jour le Profile créé automatiquement par le signal
        user.profile.role = role
        user.profile.save()

        return user


class UserSerializer(serializers.ModelSerializer):
    profile = ProfileSerializer(read_only=True)

    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'profile']