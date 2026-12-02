from django.contrib.auth import get_user_model
from django.test import TestCase

from schools.forms import CourseCreatingForm


class SchoolFormTests(TestCase):
    def test_course_form_rejects_an_unverified_school(self):
        user = get_user_model().objects.create_user(
            username="academyform", email="academyform@example.com", password="bhjnkmhu-827!", is_school=True
        )
        form = CourseCreatingForm(data={
            "school": user.school.pk, "title": "Web Development",
            "description": "Learn to build and deploy modern websites.",
            "url": "https://example.com/course", "duration_weeks": 8,
        })
        self.assertFalse(form.is_valid())
        self.assertIn("school", form.errors)

    def test_course_form_does_not_require_an_optional_logo(self):
        form = CourseCreatingForm()
        self.assertFalse(form.fields["logo"].required)
