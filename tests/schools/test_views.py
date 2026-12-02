from django.test import TestCase
from django.urls import reverse


class SchoolViewTests(TestCase):
    def test_school_directory_is_public(self):
        response = self.client.get(reverse("schools:schools_home"))
        self.assertEqual(response.status_code, 200)

    def test_course_directory_is_public(self):
        response = self.client.get(reverse("schools:course_list"))
        self.assertEqual(response.status_code, 200)
