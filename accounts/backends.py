from django.contrib.auth import get_user_model
from django.contrib.auth.backends import ModelBackend


class EmailBackend(ModelBackend):
    def authenticate(self, request, username=None, password=None, **kwargs):
        UserModel = get_user_model()

        if not username or not password:
            return

        matching_email_users = list(UserModel.objects.filter(email__iexact=username)[:2])
        if len(matching_email_users) != 1:
            return

        user = matching_email_users[0]

        if user.check_password(password) and self.user_can_authenticate(user):
            return user
