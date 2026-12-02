from django.contrib.auth import get_user_model
from django.test import TestCase

from lessons.models import Lesson


class LessonModelTests(TestCase):
    def make_lesson(self, username="teacher"):
        user = get_user_model().objects.create_user(
            username=username, email=f"{username}@example.com", password="gvhujiko89!"
        )
        return Lesson.objects.create(
            profile=user.profile, title="Python tutoring", description="A practical introduction to Python programming.",
            email=user.email, duration_weeks=4,
        )

    def test_lesson_save_generates_a_slug(self):
        lesson = self.make_lesson()
        self.assertTrue(lesson.slug.startswith("python-tutoring-"))

    def test_lesson_string_is_its_title(self):
        lesson = self.make_lesson()
        self.assertEqual(str(lesson), "Python tutoring")
