from django.db.models import Q
from django.contrib.auth.models import User
from .models import Task
from .stat_models import Statistique, Prime
from accounts.models import Profile


def compute_stats_for_user(user, year, quarter=None):
    """
    Calcule les statistiques d'un utilisateur pour une période donnée.
    - Si quarter est None → statistique ANNUELLE
    - Si quarter est 1,2,3,4 → statistique TRIMESTRIELLE
    """
    # Construire le filtre de période
    filters  = Q(assigned_to=user, project__isnull=False)
    filters &= Q(deadline__year=year)

    if quarter:
        start_month  = (quarter - 1) * 3 + 1
        end_month    = start_month + 2
        filters     &= Q(deadline__month__gte=start_month)
        filters     &= Q(deadline__month__lte=end_month)

    # Compter les tâches
    tasks       = Task.objects.filter(filters)
    tasks_total = tasks.count()

    # Tâches terminées
    tasks_done    = tasks.filter(status=Task.DONE).count()
    tasks_on_time = tasks_done

    # Calculer le pourcentage
    completion_pct = 0.0
    if tasks_total > 0:
        completion_pct = round((tasks_done / tasks_total) * 100, 2)

    # Sauvegarder ou mettre à jour la statistique
    period_type = Statistique.QUARTERLY if quarter else Statistique.ANNUAL

    stat, created = Statistique.objects.update_or_create(
        user        = user,
        year        = year,
        period_type = period_type,
        quarter     = quarter,
        defaults    = {
            'tasks_total'    : tasks_total,
            'tasks_done'     : tasks_done,
            'tasks_on_time'  : tasks_on_time,
            'completion_pct' : completion_pct,
        }
    )

    return stat


def evaluate_prime(user, year):
    """
    Calcule la prime d'un professeur pour une année donnée.
    - completion_pct == 100% → 100 000 FCFA
    - completion_pct >=  90% →  30 000 FCFA
    - completion_pct <   90% →       0 FCFA
    Seuls les PROFESSEURS ont droit à une prime.
    """
    # Vérifier que c'est bien un professeur
    try:
        if user.profile.role != Profile.PROFESSEUR:
            return 0
    except Profile.DoesNotExist:
        return 0

    # Récupérer ou calculer la statistique annuelle
    try:
        stat = Statistique.objects.get(
            user        = user,
            year        = year,
            period_type = Statistique.ANNUAL
        )
    except Statistique.DoesNotExist:
        stat = compute_stats_for_user(user, year)

    # Appliquer les règles du TP
    if stat.completion_pct >= 100:
        amount = 100000
    elif stat.completion_pct >= 90:
        amount = 30000
    else:
        amount = 0

    # Sauvegarder la prime
    prime, created = Prime.objects.update_or_create(
        user     = user,
        year     = year,
        defaults = {'amount': amount}
    )

    return amount


def compute_all_primes(year):
    """
    Calcule les primes pour TOUS les professeurs.
    Appelé par le management command.
    """
    professeurs = User.objects.filter(profile__role=Profile.PROFESSEUR)
    results     = []

    for prof in professeurs:
        stat   = compute_stats_for_user(prof, year)
        amount = evaluate_prime(prof, year)
        results.append({
            'username'       : prof.username,
            'completion_pct' : stat.completion_pct,
            'prime'          : amount,
        })

    return results