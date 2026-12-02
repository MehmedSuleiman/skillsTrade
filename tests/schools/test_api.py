from django.test import TestCase
from django.urls import reverse


class SchoolApiTests(TestCase):
    def test_school_api_directory_is_public(self):
        response = self.client.get(reverse("schools:api_school_list_create"))
        self.assertEqual(response.status_code, 200)

    def test_school_api_detail_requires_authentication(self):
        response = self.client.get(reverse("schools:api_school_detail", kwargs={"pk": 1}))
        self.assertEqual(response.status_code, 401)
