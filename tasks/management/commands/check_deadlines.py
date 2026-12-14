from django.core.management.base import BaseCommand
from tasks.services import check_upcoming_deadlines


class Command(BaseCommand):
    help = "Verifica sarcinile cu termen in urmatoarele 24 de ore folosind thread-uri."

    def handle(self, *args, **options):
        messages = check_upcoming_deadlines()
        if not messages:
            self.stdout.write(self.style.SUCCESS("Nu exista sarcini cu termen apropiat."))
            return

        self.stdout.write(self.style.WARNING("Sarcini care necesita atentie:"))
        for message in messages:
            self.stdout.write(f"- {message}")
