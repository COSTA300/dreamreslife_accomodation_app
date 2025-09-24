from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
import secrets
import string

class Command(BaseCommand):
    help = 'Resets the password for a superuser to a random string.'

    def add_arguments(self, parser):
        parser.add_argument('username', type=str, help='The username of the superuser.')

    def handle(self, *args, **options):
        username = options['username']
        try:
            user = User.objects.get(username=username, is_superuser=True)
            alphabet = string.ascii_letters + string.digits
            new_password = ''.join(secrets.choice(alphabet) for i in range(12))
            user.set_password(new_password)
            user.save()
            self.stdout.write(self.style.SUCCESS(f'Successfully reset password for user {username}.'))
            self.stdout.write(f'New password: {new_password}')
        except User.DoesNotExist:
            self.stdout.write(self.style.ERROR(f'Superuser {username} not found.'))
