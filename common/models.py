from django.core.exceptions import ValidationError
from django.db import models
from django.utils.text import slugify
from uuid import uuid4

#Logic for slug using uuid4, done with AL help
def build_slug(value: str, max_length: int = 50) -> str:
    suffix = uuid4().hex[:12]
    prefix = slugify(value)[:max_length - len(suffix) - 1].strip('-')
    return f'{prefix or "item"}-{suffix}'


class SkillCategory(models.TextChoices):
    TECHNICAL = "tech", "Technical & Digital Skills"
    CREATIVE = "creat", "Creative & Artistic Skills"
    LANGUAGE = "lang", "Language & Communication Skills"
    BUSINESS = "business", "Business & Professional Skills"
    CRAFTS = "craft", "Crafts & Manual Skills"
    LIFE = "life", "Life & Personal Development"
    SPORTS = "sports", "Sports & Physical Skills"
    SOCIAL = "social", "Social & Community Skills"
    DIGITAL_LIFESTYLE = "digital_lifestyle", "Digital Lifestyle Skills"
    ACADEMIC = "acad", "Science & Academic Skills"
    SPECIALIZED = "spec", "Specialized & Niche Skills"
    OTHER = "other", "Other Skills"

class SkillDifficulty(models.TextChoices):
    BEGINNER = "1", "Beginner"
    INTERMEDIATE = "2", "Intermediate"
    ADVANCED = "3", "Advanced"

class TimeStampModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True

class SchoolSkill(models.Model):
    school = models.ForeignKey(
        'schools.School',
        on_delete=models.CASCADE,
        related_name='school_skill',
    )
    skill = models.ForeignKey(
        'skills.Skill',
        on_delete=models.CASCADE,
        related_name='school_skill',
    )

    def clean(self) -> None:
        if not self.school.is_verified:
            raise ValidationError('School is not yet verified, and can\'t post skills.')
