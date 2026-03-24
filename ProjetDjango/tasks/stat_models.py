from django.db import models
from django.contrib.auth.models import User


class Statistique(models.Model):

    QUARTERLY = 'QUARTERLY'
    ANNUAL = 'ANNUAL'
    PERIOD_CHOICES = [
        (QUARTERLY, 'Trimestriel'),
        (ANNUAL, 'Annuel'),
    ]

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='statistiques'
    )
    period_type = models.CharField(max_length=10, choices=PERIOD_CHOICES)
    year = models.IntegerField()
    quarter = models.IntegerField(null=True, blank=True)  # 1,2,3,4 ou null si annuel
    tasks_total = models.IntegerField(default=0)
    tasks_done = models.IntegerField(default=0)
    tasks_on_time = models.IntegerField(default=0)
    completion_pct = models.FloatField(default=0.0)

    def __str__(self):
        return f"{self.user.username} - {self.period_type} {self.year}"


class Prime(models.Model):

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='primes'
    )
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    year = models.IntegerField()
    evaluated_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Prime {self.user.username}: {self.amount} FCFA ({self.year})"