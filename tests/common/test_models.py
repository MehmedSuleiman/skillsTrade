from django.test import SimpleTestCase

from common.models import SkillCategory, build_slug


class CommonModelTests(SimpleTestCase):
    def test_slug_is_url_friendly_and_contains_a_unique_suffix(self):
        slug = build_slug("Django & Web Development")
        self.assertTrue(slug.startswith("django-web-development-"))
        self.assertLessEqual(len(slug), 50)

    def test_slug_builder_handles_names_without_ascii_letters(self):
        self.assertTrue(build_slug("你好").startswith("item-"))

    def test_skill_categories_include_the_other_fallback(self):
        self.assertIn(("other", "Other Skills"), SkillCategory.choices)
