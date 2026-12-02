from django.test import SimpleTestCase

from lessons.forms import LessonCreateForm


class LessonFormTests(SimpleTestCase):
    def test_lesson_form_rejects_a_title_with_only_one_character(self):
        form = LessonCreateForm(data={"title": "x"})
        self.assertFalse(form.is_valid())
        self.assertIn("title", form.errors)

    def test_lesson_form_does_not_expose_owner_or_generated_slug(self):
        form = LessonCreateForm()
        self.assertNotIn("profile", form.fields)
        self.assertNotIn("slug", form.fields)
