from cloudinary.models import CloudinaryField
from django.contrib.auth import get_user_model
from django.core.validators import MinLengthValidator
from django.db import models

from common.models import TimeStampModel, SchoolSkill, build_slug
from skills.models import Skill


UserModel = get_user_model()

class School(TimeStampModel):
    user = models.OneToOneField(
        to = UserModel,
        on_delete=models.CASCADE,
        related_name='school',
    )
    name = models.CharField(
        blank = True,
        null = True,
        max_length=100,
        unique=True,
        validators=[
            MinLengthValidator(4),
        ]
    )

    description = models.TextField(
        blank = True,
        null = True,
        validators=[MinLengthValidator(20)],
    )

    logo = CloudinaryField(
        'image',
        blank=True,
        null=True,
    )

    website = models.URLField(
        blank=True,
        null=True,
    )

    email = models.EmailField(
        blank = True,
        null = True,
    )

    phone = models.CharField(
        max_length=30,
        blank=True,
        null=True,
    )

    city = models.CharField(
        max_length=100,
        blank=True,
        null=True,
    )
    country = models.CharField(
        max_length=100,
        blank=True,
        null=True,
    )

    address = models.CharField(
        max_length=255,
        blank=True,
        null=True,
    )

    is_verified = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)

    founded_year = models.PositiveIntegerField(
        null=True,
        blank=True
    )

    skills = models.ManyToManyField(
        to = Skill,
        through =SchoolSkill
    )

    slug = models.SlugField(
        unique=True
    )

    views = models.PositiveIntegerField(
        default = 0,
    )


    def __str__(self) -> str:
        return self.name or self.user.username

    def __repr__(self) -> str:
        return self.name or self.user.username


    def save(self, *args, **kwargs) -> None:
        if not self.slug:
            self.slug = build_slug(self.name or self.user.username)
        super().save(*args, **kwargs)

class Course(TimeStampModel):
    school = models.ForeignKey(
        to =School,
        on_delete=models.CASCADE,
        related_name='courses',
    )

    title = models.CharField(
        max_length=110
    )
    description = models.TextField(
        validators=[
            MinLengthValidator(20),
        ]
    )
    url = models.URLField()

    logo = CloudinaryField(
        'image',
        blank=True,
        null=True,
    )

    duration_weeks = models.PositiveIntegerField()

    skills = models.ManyToManyField(
        to = Skill
    )

    is_active = models.BooleanField(
        default=True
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
