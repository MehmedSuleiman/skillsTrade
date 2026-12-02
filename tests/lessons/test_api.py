from django.test import TestCase
from django.urls import reverse


class LessonApiTests(TestCase):
    def test_lesson_api_list_requires_authentication(self):
        response = self.client.get(reverse("lessons:api-list-create"))
        self.assertEqual(response.status_code, 401)

    def test_lesson_api_detail_requires_authentication(self):
        response = self.client.get(reverse("lessons:api-detail", kwargs={"pk": 1}))
        self.assertEqual(response.status_code, 401)
