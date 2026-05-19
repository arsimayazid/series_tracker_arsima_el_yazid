from django.contrib import admin
from .models import Serie, Genre, Plateforme


@admin.register(Serie)
class SerieAdmin(admin.ModelAdmin):
    list_display = ('titre', 'nb_saisons', 'nb_episodes_total', 'note', 'genre', 'date_ajout')
    list_filter = ('genre', 'plateforme', 'date_ajout')
    search_fields = ('titre',)
    list_editable = ('note',)
    ordering = ('-date_ajout',)
    filter_horizontal = ('plateforme',)


@admin.register(Genre)
class GenreAdmin(admin.ModelAdmin):
    list_display = ('nom',)


@admin.register(Plateforme)
class PlateformeAdmin(admin.ModelAdmin):
    list_display = ('nom',)