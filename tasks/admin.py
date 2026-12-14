from django.contrib import admin
from .models import Task

@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ("title", "user", "category", "priority", "status", "due_date")
    list_filter = ("status", "priority", "category")
    search_fields = ("title", "description", "user__username")
