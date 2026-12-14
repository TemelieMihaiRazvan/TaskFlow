from django.conf import settings
from django.db import models
from django.utils import timezone


class Task(models.Model):
    class Priority(models.TextChoices):
        LOW = "low", "Scăzută"
        MEDIUM = "medium", "Medie"
        HIGH = "high", "Ridicată"

    class Status(models.TextChoices):
        TODO = "todo", "De făcut"
        IN_PROGRESS = "in_progress", "În lucru"
        DONE = "done", "Finalizată"

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="tasks")
    title = models.CharField("Titlu", max_length=120)
    description = models.TextField("Descriere", blank=True)
    category = models.CharField("Categorie", max_length=50, default="General")
    priority = models.CharField("Prioritate", max_length=10, choices=Priority.choices, default=Priority.MEDIUM)
    status = models.CharField("Stare", max_length=20, choices=Status.choices, default=Status.TODO)
    due_date = models.DateField("Termen limită", null=True, blank=True)
    created_at = models.DateTimeField("Creată la", auto_now_add=True)
    updated_at = models.DateTimeField("Actualizată la", auto_now=True)

    class Meta:
        ordering = ["status", "due_date", "-created_at"]

    def __str__(self):
        return self.title

    @property
    def is_overdue(self):
        return bool(self.due_date and self.due_date < timezone.localdate() and self.status != self.Status.DONE)
