from django.contrib.auth import get_user_model
from django.test import TestCase

from schools.models import Course


class SchoolModelTests(TestCase):
    def make_school_user(self, username="schoolowner"):
        return get_user_model().objects.create_user(
            username=username, email=f"{username}@example.com", password="A-usiawjqw2!", is_school=True
        )

    def test_school_user_creation_creates_a_school_record(self):
        user = self.make_school_user()
        self.assertEqual(user.school.user_id, user.pk)

    def test_course_belongs_to_its_school_and_generates_slug(self):
        school = self.make_school_user().school
        course = Course.objects.create(
            school=school, title="Web Development", description="Learn to build and deploy modern websites.",
            url="https://example.com/course", duration_weeks=8,
        )
        self.assertEqual(course.school, school)
        self.assertTrue(course.slug.startswith("web-development-"))
