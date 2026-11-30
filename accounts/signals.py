from django.conf import settings
from django.contrib.auth.models import Group
from django.core.mail import EmailMessage
from django.db.models.signals import post_save
from django.dispatch.dispatcher import receiver
from django.template.loader import render_to_string
from .models import Profile

from schools.models import School

@receiver(post_save, sender=settings.AUTH_USER_MODEL)
def create_pofile(sender, instance, created, **kwargs):
    if created:
        if instance.is_school:
            School.objects.create(user=instance)
            school_group, _ = Group.objects.get_or_create(name="School")
            skill_group, _ = Group.objects.get_or_create(name="Skill Providers")
            instance.groups.add(school_group)
            instance.groups.add(skill_group)
        else:
            Profile.objects.create(user=instance)
            profile_group, _ = Group.objects.get_or_create(name='Profile')
            instance.groups.add(profile_group)
            skill_group, _ = Group.objects.get_or_create(name="Skill Providers")
            instance.groups.add(skill_group)



@receiver(post_save, sender=settings.AUTH_USER_MODEL)
def send_email_(sender, instance, created, **kwargs):
    if not created:
        return

    if instance.is_school:
        subject = 'Welcome to SkillsTrade for Schools'
        template_name = 'emails/school_registration.html'
    else:
        subject = 'Welcome to SkillsTrade'
        template_name = 'emails/new_user_profile.html'

    html_body = render_to_string(template_name, {'user': instance})
    message = EmailMessage(
        subject=subject,
        body=html_body,
        from_email=settings.COMPANY_EMAIL,
        to=[instance.email],
    )
    message.content_subtype = 'html'
    message.send(fail_silently=True)
