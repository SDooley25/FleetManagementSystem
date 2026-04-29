from django.test import TestCase
from django.contrib.auth.models import User
from .forms import CustomLoginForm, CustomRegisterForm


class RegisterFormTest(TestCase):
    def test_valid_registration(self):
        form_data = {
            'username': 'testuser',
            'password1': 'securepass123',
            'password2': 'securepass123'
        }
        form = CustomRegisterForm(data=form_data)
        self.assertTrue(form.is_valid())

    def test_password_mismatch(self):
        form_data = {
            'username': 'testuser',
            'password1': 'securepass123',
            'password2': 'wrongpass'
        }
        form = CustomRegisterForm(data=form_data)
        self.assertFalse(form.is_valid())
        self.assertIn('password2', form.errors)
        self.assertIn('The two password fields didn’t match.', form.errors['password2'])

    def test_missing_fields(self):
        form = CustomRegisterForm(data={})
        self.assertFalse(form.is_valid())
        self.assertIn('username', form.errors)
        self.assertIn('password1', form.errors)
        self.assertIn('password2', form.errors)

    def test_register_form_rejects_long_input(self):
        form = CustomRegisterForm(data={
            'username': 'a' * 151,
            'password1': 'p' * 129,
            'password2': 'p' * 129
        })
        self.assertFalse(form.is_valid())
        self.assertIn('username', form.errors)


class LoginFormTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='securepass123')

    def test_valid_login(self):
        form_data = {
            'username': 'testuser',
            'password': 'securepass123'
        }
        form = CustomLoginForm(data=form_data)
        self.assertTrue(form.is_valid())

    def test_invalid_login(self):
        form_data = {
            'username': 'testuser',
            'password': 'wrongpass'
        }
        form = CustomLoginForm(data=form_data)
        self.assertFalse(form.is_valid())

    def test_missing_login_fields(self):
        form = CustomLoginForm(data={})
        self.assertFalse(form.is_valid())
        self.assertIn('username', form.errors)
        self.assertIn('password', form.errors)

    def test_login_form_rejects_long_input(self):
        form = CustomLoginForm(data={
            'username': 'a' * 1000,
            'password': 'p' * 1000
        })
        self.assertFalse(form.is_valid())
        self.assertTrue(len(form.errors) == 1)

