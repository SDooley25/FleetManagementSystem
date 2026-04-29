import os
import sys
from django.core.management import execute_from_command_line
import importlib

# Set the Django settings module (adjust as needed)
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'FleetManagementSystem.FleetManagementSystem.settings')


def main():
    execute_from_command_line(['main.py', 'runserver'])


if __name__ == '__main__':
    main()
