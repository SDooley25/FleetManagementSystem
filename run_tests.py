import os
import sys
import django
from django.test.utils import get_runner
from django.conf import settings


sys.path.append(os.path.dirname(__file__))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'FleetManagementSystem.FleetManagementSystem.settings')
django.setup()


def run_all_tests():
    TestRunner = get_runner(settings)
    test_runner = TestRunner()
    failures = test_runner.run_tests(['FleetManagementSystem.FleetManagementSystem.tests','FleetManagementSystem.vehicles.tests'])
    sys.exit(bool(failures))


if __name__ == '__main__':
    run_all_tests()

