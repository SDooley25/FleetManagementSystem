from django.test import TestCase
from FleetManagementSystem.vehicles.forms import StorageSiteForm, VehicleForm
from FleetManagementSystem.vehicles.models import StorageSite
from datetime import date, timedelta


class StorageSiteFormTests(TestCase):

    def setUp(self):
        self.valid_data = {
            'name': 'Main Storage',
            'address': '123 Fleet Street',
            'postcode': 'AB12 3CD',
            'max_vehicle_capacity': 10,
            'has_repair_station': True,
            'in_use_date': date.today(),
            'out_use_date': date.today() + timedelta(days=30)
        }

    def test_valid_form(self):
        form = StorageSiteForm(data=self.valid_data)
        self.assertTrue(form.is_valid())

    def test_missing_required_fields(self):
        required_fields = ['name', 'address', 'postcode', 'max_vehicle_capacity']
        for field in required_fields:
            data = self.valid_data.copy()
            data[field] = ''
            form = StorageSiteForm(data=data)
            self.assertFalse(form.is_valid(), msg=f"{field} should be required")
            self.assertIn(field, form.errors)

    def test_exceeding_max_lengths(self):
        data = self.valid_data.copy()
        data['name'] = 'n' * 201
        data['address'] = 'a' * 501
        data['postcode'] = 'p' * 21
        form = StorageSiteForm(data=data)
        self.assertFalse(form.is_valid())
        self.assertIn('name', form.errors)
        self.assertIn('address', form.errors)
        self.assertIn('postcode', form.errors)

    def test_negative_capacity(self):
        data = self.valid_data.copy()
        data['max_vehicle_capacity'] = -1
        form = StorageSiteForm(data=data)
        self.assertFalse(form.is_valid())
        self.assertIn('max_vehicle_capacity', form.errors)

    def test_out_use_date_before_in_use_date(self):
        data = self.valid_data.copy()
        data['in_use_date'] = date.today()
        data['out_use_date'] = date.today() - timedelta(days=1)
        form = StorageSiteForm(data=data)
        self.assertFalse(form.is_valid())
        self.assertIn('out_use_date', form.errors)


class VehicleFormTests(TestCase):

    def setUp(self):
        self.site = StorageSite.objects.create(
            name="Depot A",
            address="123 Fleet Street",
            postcode="AB12 3CD",
            max_vehicle_capacity=50,
            has_repair_station=True
        )

        self.valid_data = {
            'make': 'Toyota',
            'model': 'Corolla',
            'fuel_type': 'PE',
            'engine_size': 1.6,
            'date_of_registration': date.today() - timedelta(days=365),
            'last_mot_date': date.today(),
            'last_mot_mileage': 15000,
            'main_storage_site': self.site.id
        }

    def test_valid_form(self):
        form = VehicleForm(data=self.valid_data)
        self.assertTrue(form.is_valid())

    def test_missing_required_fields(self):
        required_fields = ['make', 'model', 'fuel_type', 'engine_size', 'date_of_registration', 'main_storage_site']
        for field in required_fields:
            data = self.valid_data.copy()
            data[field] = ''
            form = VehicleForm(data=data)
            self.assertFalse(form.is_valid(), msg=f"{field} should be required")
            self.assertIn(field, form.errors)

    def test_last_mot_date_before_registration(self):
        data = self.valid_data.copy()
        data['last_mot_date'] = data['date_of_registration'] - timedelta(days=1)
        form = VehicleForm(data=data)
        self.assertFalse(form.is_valid())
        self.assertIn('last_mot_date', form.errors)

    def test_negative_engine_size(self):
        data = self.valid_data.copy()
        data['engine_size'] = -1.0
        form = VehicleForm(data=data)
        self.assertFalse(form.is_valid())
        self.assertIn('engine_size', form.errors)

    def test_negative_mileage(self):
        data = self.valid_data.copy()
        data['last_mot_mileage'] = -100
        form = VehicleForm(data=data)
        self.assertFalse(form.is_valid())
        self.assertIn('last_mot_mileage', form.errors)
