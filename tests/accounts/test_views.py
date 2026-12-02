from django.test import TestCase
from django.urls import reverse


class AccountViewTests(TestCase):
    def test_registration_page_is_available_to_anonymous_visitors(self):
        response = self.client.get(reverse("accounts:register"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Create your account")

    def test_profile_update_redirects_anonymous_visitors_to_login(self):
        response = self.client.get(reverse("accounts:profile-update", kwargs={"pk": 1}))
        self.assertEqual(response.status_code, 302)
        self.assertIn(reverse("accounts:login"), response.url)
