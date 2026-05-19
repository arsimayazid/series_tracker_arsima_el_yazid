from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from django.contrib.auth.models import User


class Genre(models.Model):
    nom = models.CharField(max_length=50, unique=True, verbose_name="Nom du genre")

    class Meta:
        verbose_name = "Genre"
        verbose_name_plural = "Genres"

    def __str__(self):
        return self.nom


class Plateforme(models.Model):
    nom = models.CharField(max_length=50, unique=True, verbose_name="Nom de la plateforme")

    class Meta:
        verbose_name = "Plateforme"
        verbose_name_plural = "Plateformes"

    def __str__(self):
        return self.nom


def serie_image_path(instance, filename):
    return f'series/{instance.titre.replace(" ", "_")}_{filename}'


class Serie(models.Model):
    titre = models.CharField(
        max_length=200,
        verbose_name="Titre de la série"
    )

    nb_saisons = models.PositiveIntegerField(
        default=1,
        verbose_name="Nombre de saisons"
    )

    nb_episodes_total = models.PositiveIntegerField(
        default=1,
        verbose_name="Nombre total d'épisodes"
    )

    note = models.DecimalField(
        max_digits=3,
        decimal_places=1,
        default=0,
        validators=[
            MinValueValidator(0),
            MaxValueValidator(10)
        ],
        verbose_name="Note (0-10)"
    )

    genre = models.ForeignKey(
        Genre,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name="Genre"
    )


    plateforme = models.ManyToManyField(
        Plateforme,
        blank=True,
        verbose_name="Plateformes"
    )

    image = models.ImageField(
        upload_to=serie_image_path,
        blank=True,
        null=True,
        verbose_name="Image de la série"
    )

    description = models.TextField(
        blank=True,
        verbose_name="Description"
    )

    date_ajout = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Date d'ajout"
    )

    class Meta:
        verbose_name = "Série"
        verbose_name_plural = "Séries"
        ordering = ['-date_ajout']

    def __str__(self):
        return self.titre

    @property
    def etoiles(self):
        return range(int(self.note // 2))

    @property
    def etoiles_vides(self):
        return range(5 - int(self.note // 2))

    @property
    def plateformes_list(self):
        return ", ".join([p.nom for p in self.plateforme.all()])


class Progression(models.Model):
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    serie = models.ForeignKey(
        Serie,
        on_delete=models.CASCADE
    )

    saison_actuelle = models.PositiveIntegerField(
        default=1
    )

    episode_actuel = models.PositiveIntegerField(
        default=0
    )

    class Meta:
        unique_together = ('user', 'serie')

    def __str__(self):
        return f"{self.user.username} - {self.serie.titre}"

    @property
    def progression_pourcentage(self):
        if self.serie.nb_episodes_total <= 0:
            return 0
        pourcentage = (
            self.episode_actuel / self.serie.nb_episodes_total
        ) * 100
        return int(pourcentage)

