from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
import os

class Command(BaseCommand):
    def handle(self, *args, **options):
        if not User.objects.filter(username=os.environ.get('ADMIN_USER')).exists():
            User.objects.create_superuser(os.environ.get('ADMIN_USER'), '', os.environ.get('ADMIN_PASS'))
            self.stdout.write(self.style.SUCCESS('Successfully created a new superuser'))