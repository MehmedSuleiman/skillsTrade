from django.contrib import admin
from unfold.admin import ModelAdmin

from .models import Course, School

@admin.register(School)
class SchoolAdmin(ModelAdmin):
    list_display = (
        "name",
        "city",
        "country",
        "email",
        "is_verified",
        "is_active",
        "updated_at",
    )
    list_filter = ("is_verified", "is_active", "country", "city")
    search_fields = ("name", "email", "city", "country", "slug")
    readonly_fields = ("slug", "views", "created_at", "updated_at")
    list_editable = ("is_verified", "is_active")
    list_per_page = 25


@admin.register(Course)
class CourseAdmin(ModelAdmin):
    list_display = (
        "title",
        "school",
        "duration_weeks",
        "is_active",
        "views",
        "updated_at",
    )
    list_filter = ("is_active", "school", "created_at")
    search_fields = ("title", "description", "school__name", "slug")
    autocomplete_fields = ("school", "skills")
    readonly_fields = ("slug", "views", "created_at", "updated_at")
    list_editable = ("is_active",)
    list_per_page = 25
