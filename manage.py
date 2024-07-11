#!/usr/bin/env python
"""Django's command-line utility for administrative tasks."""
import os
import sys


def main():
    """Run administrative tasks."""
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'aipurpose.settings')
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
        
        ) from exc
    execute_from_command_line(sys.argv)


if __name__ == '__main__':
    main()
from django.contrib.auth.models import User
user = User.objects.get(username='your_username')
user.set_password('new_password')
user.save()