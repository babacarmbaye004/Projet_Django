from django.core.management.base import BaseCommand
from tasks.services import compute_all_primes


class Command(BaseCommand):
    help = 'Calcule les primes pour tous les professeurs'

    def add_arguments(self, parser):
        parser.add_argument(
            '--year',
            type=int,
            default=2026,
            help='Année pour le calcul des primes (défaut: 2026)'
        )

    def handle(self, *args, **options):
        year = options['year']

        self.stdout.write(
            self.style.WARNING(
                f'\nCalcul des primes pour l\'année {year}...\n'
            )
        )

        results = compute_all_primes(year)

        if not results:
            self.stdout.write(
                self.style.ERROR('Aucun professeur trouvé.')
            )
            return

        # Afficher les résultats
        self.stdout.write('-' * 50)
        for r in results:
            if r['prime'] == 100000:
                style = self.style.SUCCESS
            elif r['prime'] == 30000:
                style = self.style.WARNING
            else:
                style = self.style.ERROR

            self.stdout.write(
                style(
                    f"  {r['username']:20} "
                    f"| {r['completion_pct']:6.1f}% "
                    f"| {r['prime']:>10} FCFA"
                )
            )

        self.stdout.write('-' * 50)
        self.stdout.write(
            self.style.SUCCESS(
                f'\nCalcul terminé pour {len(results)} professeur(s).\n'
            )
        )