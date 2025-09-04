from django.core.management.base import BaseCommand
from voters.models import Voter


class Command(BaseCommand):
    help = "Create a superuser for the Voter model"

    def add_arguments(self, parser):
        parser.add_argument('--username', type=str, help="Username (First name in ID)")
        parser.add_argument('--password', type=str, help="Password (ID number)")

    def handle(self, *args, **options):
        username = options['username']
        password = options['password']

        if not username or not password:
            self.stdout.write(self.style.ERROR("You must provide --username and --password"))
            return

        if Voter.objects.filter(username=username).exists():
            self.stdout.write(self.style.WARNING(f"User '{username}' already exists."))
            return

        user = Voter.objects.create_superuser(username=username, password=password)
        self.stdout.write(self.style.SUCCESS(f"Superuser '{username}' created successfully!"))
