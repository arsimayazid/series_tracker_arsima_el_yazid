from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    dependencies = [
        ('series', '0008_evaluation'),
    ]

    operations = [
        migrations.AlterField(
            model_name='evaluation',
            name='serie',
            field=models.ForeignKey(
                blank=True,
                null=True,
                on_delete=django.db.models.deletion.SET_NULL,
                related_name='evaluations',
                to='series.serie',
                verbose_name='Série',
            ),
        ),
    ]
