from django.contrib.auth import get_user_model
from django.test import TestCase

from skills.models import Skill


class SkillModelTests(TestCase):
    def make_skill(self, name="Python Basics"):
        user = get_user_model().objects.create_user(
            username="skillowner", email="skillowner@example.com", password="sbnjmawkq-187!"
        )
        return Skill.objects.create(user=user, name=name, category="tech", difficulty="1")

    def test_skill_save_generates_a_slug(self):
        skill = self.make_skill()
        self.assertTrue(skill.slug.startswith("python-basics-"))

    def test_skill_defaults_to_active(self):
        self.assertTrue(self.make_skill().is_active)
