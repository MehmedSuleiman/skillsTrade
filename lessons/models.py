from cloudinary.models import CloudinaryField
from django.core.validators import MinLengthValidator
from django.db import models

from common.models import TimeStampModel, build_slug

class Lesson(TimeStampModel):
    profile = models.ForeignKey(
        to ='accounts.Profile',
        on_delete=models.CASCADE,
        related_name='lessons',
    )

    title = models.CharField(
        max_length=110,
        validators=[
            MinLengthValidator(2)
        ],
    )
    description = models.TextField(
        validators=[
            MinLengthValidator(20),
        ]
    )
    url = models.URLField(
        blank=True,
        null=True,
    )
    phone_number = models.CharField(
        blank=True,
        null=True,
    )

    email = models.EmailField()

    logo = CloudinaryField(
        'image',
        blank=True,
        null=True,
    )

    duration_weeks = models.PositiveIntegerField()

    skills = models.ManyToManyField(
        to = 'skills.Skill',
        related_name='skills',
    )

    slug = models.SlugField(
        unique=True,
    )

    views = models.PositiveIntegerField(
        default=0,
    )

    def __str__(self) -> str:
        return self.title

    def __repr__(self) -> str:
        return self.title

    def save(self, *args, **kwargs) -> None:
        if not self.slug:
            self.slug = build_slug(self.title)

        super().save(*args, **kwargs)

