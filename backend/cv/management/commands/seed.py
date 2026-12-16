from django.core.management import call_command
from django.core.management.base import BaseCommand

from cv.models import Profile


class Command(BaseCommand):
    help = "Load the initial portfolio content if the database is empty."

    def handle(self, *args, **options):
        if Profile.objects.exists():
            self.stdout.write("Content already present, nothing to seed.")
            return
        call_command("loaddata", "initial", verbosity=0)
        self.stdout.write(self.style.SUCCESS("Initial content loaded."))
