from django.contrib import admin
from unfold.admin import ModelAdmin

from .models import Lesson


@admin.register(Lesson)
class LessonAdmin(ModelAdmin):
    list_display = (
        "title",
        "profile",
        "duration_weeks",
        "email",
        "views",
        "updated_at",
    )
    list_filter = ("duration_weeks", "created_at")
    search_fields = ("title", "description", "email", "profile__user__email", "slug")
    autocomplete_fields = ("profile", "skills")
    readonly_fields = ("slug", "views", "created_at", "updated_at")
    list_per_page = 25
