from django.test import TestCase
from django.urls import reverse


class SkillApiTests(TestCase):
    def test_skill_api_list_requires_authentication(self):
        response = self.client.get(reverse("skills:APIListCreateSkills"))
        self.assertEqual(response.status_code, 401)

    def test_skill_api_detail_requires_authentication(self):
        response = self.client.get(reverse("skills:APIRetrieveUpdateDestroySkill", kwargs={"pk": 1}))
        self.assertEqual(response.status_code, 401)
