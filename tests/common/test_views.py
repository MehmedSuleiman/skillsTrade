from django.test import TestCase
from django.urls import reverse


class CommonViewTests(TestCase):
    def test_homepage_renders_successfully(self):
        response = self.client.get(reverse("common:home"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "SkillsTrade")

    def test_unknown_url_returns_not_found_page(self):
        response = self.client.get("/this-page-does-not-exist/")
        self.assertEqual(response.status_code, 404)
