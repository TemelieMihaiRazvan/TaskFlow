from concurrent.futures import ThreadPoolExecutor
from datetime import timedelta
from django.utils import timezone
from .models import Task


def _count_all(user_id):
    return Task.objects.filter(user_id=user_id).count()


def _count_done(user_id):
    return Task.objects.filter(user_id=user_id, status=Task.Status.DONE).count()


def _count_active_and_overdue(user_id):
    today = timezone.localdate()
    active = Task.objects.filter(user_id=user_id).exclude(status=Task.Status.DONE).count()
    overdue = Task.objects.filter(
        user_id=user_id,
        due_date__lt=today
    ).exclude(status=Task.Status.DONE).count()
    return {"active": active, "overdue": overdue}


def get_dashboard_statistics(user_id):
    """Ruleaza calcule independente in thread-uri diferite."""
    with ThreadPoolExecutor(max_workers=3) as executor:
        all_future = executor.submit(_count_all, user_id)
        done_future = executor.submit(_count_done, user_id)
        active_future = executor.submit(_count_active_and_overdue, user_id)

        return {
            "total": all_future.result(),
            "completed": done_future.result(),
            **active_future.result(),
        }


def check_one_deadline(task_id):
    """Verifica daca o sarcina are termen in urmatoarele 24 de ore."""
    now = timezone.localdate()
    task = Task.objects.filter(pk=task_id).first()
    if not task or not task.due_date or task.status == Task.Status.DONE:
        return None

    if now <= task.due_date <= now + timedelta(days=1):
        return f"Se apropie termenul: «{task.title}» ({task.due_date})"
    return None


def check_upcoming_deadlines(user_id=None):
    today = timezone.localdate()
    queryset = Task.objects.exclude(status=Task.Status.DONE).filter(
        due_date__gte=today,
        due_date__lte=today + timedelta(days=1),
    )
    if user_id is not None:
        queryset = queryset.filter(user_id=user_id)

    task_ids = list(queryset.values_list("id", flat=True))
    if not task_ids:
        return []

    with ThreadPoolExecutor(max_workers=min(5, len(task_ids))) as executor:
        results = executor.map(check_one_deadline, task_ids)
        return [message for message in results if message]
