from django.test import TestCase
from django.urls import reverse


class AccountApiTests(TestCase):
    def test_account_api_list_requires_authentication(self):
        response = self.client.get(reverse("accounts:api-list-create"))
        self.assertEqual(response.status_code, 401)

    def test_account_api_detail_requires_authentication(self):
        response = self.client.get(reverse("accounts:api-detail", kwargs={"pk": 1}))
        self.assertEqual(response.status_code, 401)
