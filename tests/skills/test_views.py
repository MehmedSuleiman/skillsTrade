from django.test import TestCase
from django.urls import reverse


class SkillViewTests(TestCase):
    def test_skill_category_page_is_public(self):
        response = self.client.get(reverse("skills:skills_type", kwargs={"skills_type": "tech"}))
        self.assertEqual(response.status_code, 200)

    def test_skill_creation_requires_login(self):
        response = self.client.get(reverse("skills:create-skill"))
        self.assertEqual(response.status_code, 302)
        self.assertIn(reverse("accounts:login"), response.url)
