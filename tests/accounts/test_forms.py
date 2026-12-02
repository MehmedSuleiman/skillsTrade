from django.contrib.auth import get_user_model
from django.test import TestCase

from accounts.forms import CustomUserCreationForm


class AccountFormTests(TestCase):
    def test_registration_rejects_an_email_already_in_use(self):
        get_user_model().objects.create_user(
            username="existing", email="taken@example.com", password="dftyghjcrfvg-567!"
        )
        form = CustomUserCreationForm(data={
            "username": "another", "email": "TAKEN@example.com",
            "password1": "edrc56tvbyunmio-!", "password2": "edrc56tvbyunmio-!",
        })
        self.assertFalse(form.is_valid())
        self.assertIn("email", form.errors)

    def test_registration_rejects_mismatched_passwords(self):
        form = CustomUserCreationForm(data={
            "username": "newmember", "email": "new@example.com",
            "password1": "gbrhekol748@", "password2": "rfybucjikolqpa9292",
        })
        self.assertFalse(form.is_valid())
        self.assertIn("password2", form.errors)
