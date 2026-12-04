from celery import shared_task
from django.conf import settings
from django.core.mail import EmailMessage
from django.template.loader import render_to_string

from django.contrib.auth import get_user_model

User = get_user_model()


@shared_task(autoretry_for=(Exception,) ,retry_backoff=True, retry_kwargs={"max_retries": 5},)
def send_welcome_email(user_id):
    User = get_user_model()
    try:
        user = User.objects.get(pk=user_id)
    except User.DoesNotExist:
        return

    if user.is_school:
        subject = "Welcome to SkillsTrade for Schools"
        template_name = "emails/school_registration.html"
    else:
        subject = "Welcome to SkillsTrade"
        template_name = "emails/new_user_profile.html"

    html_body = render_to_string(template_name, {"user": user})
    message = EmailMessage(
        subject=subject,
        body=html_body,
        from_email=settings.DEFAULT_FROM_EMAIL,
        to=[user.email],
    )
    message.content_subtype = "html"
    message.send()
