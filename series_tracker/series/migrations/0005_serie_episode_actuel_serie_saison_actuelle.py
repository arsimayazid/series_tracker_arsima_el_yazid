from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('series', '0004_remove_serie_episode_actuel_remove_serie_nb_episodes_and_more'),
    ]

    operations = [
        migrations.AddField(
            model_name='serie',
            name='saison_actuelle',
            field=models.PositiveIntegerField(default=1, verbose_name='Saison en cours'),
        ),
        migrations.AddField(
            model_name='serie',
            name='episode_actuel',
            field=models.PositiveIntegerField(default=0, verbose_name='Épisode en cours'),
        ),
    ]