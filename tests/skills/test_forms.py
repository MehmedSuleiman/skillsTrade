from django.test import SimpleTestCase

from skills.forms import CreateSkillForm, EditSkillForm


class SkillFormTests(SimpleTestCase):
    def test_create_form_rejects_a_name_shorter_than_five_characters(self):
        form = CreateSkillForm(data={"name": "Rust", "category": "tech", "difficulty": "1"})
        self.assertFalse(form.is_valid())
        self.assertIn("name", form.errors)

    def test_edit_form_makes_the_skill_name_read_only(self):
        form = EditSkillForm()
        self.assertEqual(form.fields["name"].widget.attrs.get("readonly"), "readonly")
