from django.test import TestCase
from django.urls import reverse


class LessonViewTests(TestCase):
    def test_lesson_listing_is_public(self):
        response = self.client.get(reverse("lessons:lessons"))
        self.assertEqual(response.status_code, 200)

    def test_lesson_creation_requires_login(self):
        response = self.client.get(reverse("lessons:create"))
        self.assertEqual(response.status_code, 302)
        self.assertIn(reverse("accounts:login"), response.url)
