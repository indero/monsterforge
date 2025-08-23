from typing import Any

from django.apps import AppConfig
from django.db.models.signals import post_migrate

PAPERMINIS_TEMP_GROUP = "temp"

class PaperminisConfig(AppConfig):
    name = 'paperminis'

    def ready(self) -> None:
        # Connect a handler that runs after migrations
        post_migrate.connect(self.setup_group, sender=self)

    @staticmethod
    def setup_group(**kwargs: Any) -> None:
        # Ensure the MyApp Admin group exists.
        from django.contrib.auth.models import Group

        Group.objects.get_or_create(name=PAPERMINIS_TEMP_GROUP)

