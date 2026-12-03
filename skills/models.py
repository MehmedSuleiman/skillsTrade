from cloudinary.models import CloudinaryField
from django.conf import settings
from django.core.validators import MinLengthValidator
from django.db import models

from common.models import SkillCategory, SkillDifficulty, TimeStampModel, build_slug

class Skill(TimeStampModel):
    user = models.ForeignKey(
        to = settings.AUTH_USER_MODEL,
        on_delete = models.CASCADE,
        related_name = 'skills',
    )
    category = models.CharField(
        max_length = 100,
        choices = SkillCategory.choices,
        default = SkillCategory.OTHER,
    )

    name = models.CharField(
        max_length = 100,
        unique= True,
        validators=[
            MinLengthValidator(5),
        ]
    )

    difficulty = models.CharField(
        max_length = 13,
        choices = SkillDifficulty.choices,
    )

    description = models.CharField(
        blank = True,
        null = True,
        validators=[
            MinLengthValidator(20),
        ]
    )

    is_active = models.BooleanField(
        default = True,
    )

    badge = CloudinaryField(
        'image',
        blank = True,
        null = True,
    )

    related_skills = models.ManyToManyField(
        to = 'self',
        blank = True,
    )

    slug = models.SlugField(
        blank = True,
        unique = True,
    )
    views = models.PositiveIntegerField(
        default = 0,
    )

    def __str__(self) -> str:
        return self.name

    def __repr__(self) -> str:
        return self.name


    def save(self, *args, **kwargs) -> None:
        if not self.slug:
            self.slug = build_slug(self.name)
        super().save(*args, **kwargs)
