from rest_framework import serializers
from .stat_models import Statistique, Prime


class StatistiqueSerializer(serializers.ModelSerializer):
    username = serializers.SerializerMethodField()

    class Meta:
        model  = Statistique
        fields = [
            'id', 'username', 'period_type', 'year',
            'quarter', 'tasks_total', 'tasks_done',
            'completion_pct'
        ]

    def get_username(self, obj):
        return obj.user.username


class PrimeSerializer(serializers.ModelSerializer):
    username = serializers.SerializerMethodField()

    class Meta:
        model  = Prime
        fields = ['id', 'username', 'amount', 'year', 'evaluated_at']

    def get_username(self, obj):
        return obj.user.username