from django.contrib.auth import get_user_model
from django.test import TestCase


class AccountModelTests(TestCase):
    def test_regular_user_creation_also_creates_profile(self):
        user = get_user_model().objects.create_user(
            username="learner", email="learner@example.com", password="ftgyhujikobhu56!"
        )
        self.assertEqual(user.profile.user_id, user.pk)

    def test_new_regular_user_is_added_to_profile_group(self):
        user = get_user_model().objects.create_user(
            username="member", email="member@example.com", password="xfghjgfdr45!"
        )
        self.assertTrue(user.groups.filter(name="Profile").exists())

    def test_new_school_user_receives_school_record(self):
        user = get_user_model().objects.create_user(
            username="academy", email="academy@example.com", password="rctvybuiko-!78", is_school=True
        )
        self.assertEqual(user.school.user_id, user.pk)
