from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.db.models import Q
from .forms import RegisterForm, TaskForm
from .models import Task
from .services import get_dashboard_statistics


def register(request):
    if request.user.is_authenticated:
        return redirect("dashboard")

    form = RegisterForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.save()
        login(request, user)
        messages.success(request, "Contul a fost creat. Bine ai venit în TaskFlow!")
        return redirect("dashboard")
    return render(request, "tasks/register.html", {"form": form})


@login_required
def dashboard(request):
    tasks = Task.objects.filter(user=request.user)
    search = request.GET.get("q", "").strip()
    status = request.GET.get("status", "")

    if search:
        tasks = tasks.filter(Q(title__icontains=search) | Q(description__icontains=search))
    if status in dict(Task.Status.choices):
        tasks = tasks.filter(status=status)

    stats = get_dashboard_statistics(request.user.id)
    return render(request, "tasks/dashboard.html", {
        "tasks": tasks,
        "stats": stats,
        "search": search,
        "selected_status": status,
    })


@login_required
def task_create(request):
    form = TaskForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        task = form.save(commit=False)
        task.user = request.user
        task.save()
        messages.success(request, "Sarcina a fost adăugată.")
        return redirect("dashboard")
    return render(request, "tasks/task_form.html", {"form": form, "page_title": "Adaugă o sarcină"})


@login_required
def task_update(request, pk):
    task = get_object_or_404(Task, pk=pk, user=request.user)
    form = TaskForm(request.POST or None, instance=task)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Sarcina a fost actualizată.")
        return redirect("dashboard")
    return render(request, "tasks/task_form.html", {"form": form, "page_title": "Editează sarcina"})


@login_required
def task_delete(request, pk):
    task = get_object_or_404(Task, pk=pk, user=request.user)
    if request.method == "POST":
        task.delete()
        messages.success(request, "Sarcina a fost ștearsă.")
        return redirect("dashboard")
    return render(request, "tasks/task_confirm_delete.html", {"task": task})
