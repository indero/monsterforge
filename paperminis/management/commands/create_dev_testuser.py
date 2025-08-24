import os

from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model

class Command(BaseCommand):
    help = "Create a default dev superuser (only in dev environments)."

    def handle(self, *args, **options):
        if os.getenv("DJANGO_ENV") not in {"dev", "development", "local"}:
            self.stdout.write(self.style.WARNING("Not in dev — skipping superuser creation"))
            return

        User = get_user_model()
        username = "john"
        email = "john@example.com"
        password = "john"
        identifier = username if User.USERNAME_FIELD == "username" else email

        if not User.objects.filter(**{User.USERNAME_FIELD: identifier}).exists():
            User.objects.create_user(email=email, password=password)
            self.stdout.write(self.style.SUCCESS(f"User '{username}' created."))
        else:
            self.stdout.write(self.style.NOTICE(f"User '{username}' already exists."))
