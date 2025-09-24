from django.core.management.base import BaseCommand
from django.contrib.auth.models import User

class Command(BaseCommand):
    help = 'Lists all superusers.'

    def handle(self, *args, **options):
        superusers = User.objects.filter(is_superuser=True)
        if superusers:
            self.stdout.write(self.style.SUCCESS('Superusers found:'))
            for user in superusers:
                self.stdout.write(f'- {user.username}')
        else:
            self.stdout.write(self.style.WARNING('No superusers found.'))
