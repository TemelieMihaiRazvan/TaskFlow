

import django.db.models.deletion
from django.conf import settings
from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = [
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.CreateModel(
            name='Task',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('title', models.CharField(max_length=120, verbose_name='Titlu')),
                ('description', models.TextField(blank=True, verbose_name='Descriere')),
                ('category', models.CharField(default='General', max_length=50, verbose_name='Categorie')),
                ('priority', models.CharField(choices=[('low', 'Scăzută'), ('medium', 'Medie'), ('high', 'Ridicată')], default='medium', max_length=10, verbose_name='Prioritate')),
                ('status', models.CharField(choices=[('todo', 'De făcut'), ('in_progress', 'În lucru'), ('done', 'Finalizată')], default='todo', max_length=20, verbose_name='Stare')),
                ('due_date', models.DateField(blank=True, null=True, verbose_name='Termen limită')),
                ('created_at', models.DateTimeField(auto_now_add=True, verbose_name='Creată la')),
                ('updated_at', models.DateTimeField(auto_now=True, verbose_name='Actualizată la')),
                ('user', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='tasks', to=settings.AUTH_USER_MODEL)),
            ],
            options={
                'ordering': ['status', 'due_date', '-created_at'],
            },
        ),
    ]
