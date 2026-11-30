from django.conf import settings
from django.contrib.auth.models import Group
from django.db import transaction
from django.db.models.signals import post_save
from django.dispatch.dispatcher import receiver

from .tasks import send_welcome_email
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
    transaction.on_commit(lambda: send_welcome_email.delay(instance.pk))
