from django.core.management.base import BaseCommand
from series.models import Genre, Plateforme


class Command(BaseCommand):
    help = 'Initialize genres and plateformes'

    def handle(self, *args, **kwargs):
        genres = ['Action', 'Comédie', 'Drame', 'Sci-Fi', 'Thriller', 'Horreur', 'Romance', 'Documentaire']
        plateformes = ['Netflix', 'Disney+', 'HBO', 'Amazon Prime', 'Apple TV+', 'Paramount+', 'Canal+']

        for genre in genres:
            Genre.objects.get_or_create(nom=genre)
            self.stdout.write(self.style.SUCCESS(f'Genre créé: {genre}'))

        for plateforme in plateformes:
            Plateforme.objects.get_or_create(nom=plateforme)
            self.stdout.write(self.style.SUCCESS(f'Plateforme créée: {plateforme}'))

        self.stdout.write(self.style.SUCCESS('✅ Données initialisées avec succès !'))