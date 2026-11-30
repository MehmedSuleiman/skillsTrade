from django.db import migrations

GROUPS_PERMISSIONS = {
    "Admins": {
        "accounts": ("view_appuser", "delete_appuser"),
        "skills": ("view_skill", "delete_skill"),
        "lessons": ("view_lesson", "delete_lesson"),
        "schools": ("view_school","delete_school", "view_course", "delete_course"),
    },
    "Skill Providers": {
        "skills": ("view_skill", "add_skill", "change_skill", "delete_skill"),
        "lessons": ("view_lesson", "add_lesson", "change_lesson", "delete_lesson"),
        "accounts": ("view_profile", "change_profile"),
    },
    "School": {
        "schools": (
            "view_school", "change_school", "delete_school",
            "view_course", "add_course", "change_course", "delete_course",
        ),
        "skills": ("view_skill",),
        "lessons": ("view_lesson",),
        "accounts": ("view_profile",),
    },
    "Profile": {
        "accounts": (
            "view_profile", "change_profile", "delete_profile",
        ),
        "lessons": ("view_lesson", "add_lesson", "change_lesson", "delete_lesson"),
        "skills": ("view_skill",),
        "schools": (
            "view_school", "view_course"),
    },
}


def create_groups_and_assign_permissions(apps, schema_editor):
    Group = apps.get_model("auth", "Group")
    ContentType = apps.get_model("contenttypes", "ContentType")
    Permission = apps.get_model("auth", "Permission")
    database = schema_editor.connection.alias

#TODO: This code need better version
    for group_name, app_permissions in GROUPS_PERMISSIONS.items():
        group, _ = Group.objects.using(database).get_or_create(name=group_name)
        for app_label, codenames in app_permissions.items():
            for codename in codenames:
                model_name = codename.split("_", 1)[1]
                content_type, _ = ContentType.objects.using(database).get_or_create(
                    app_label=app_label,
                    model=model_name,
                )
                Permission.objects.using(database).get_or_create(
                    content_type=content_type,
                    codename=codename,
                    defaults={"name": codename.replace("_", " ").capitalize()},
                )
                permission = Permission.objects.using(database).get(
                    content_type=content_type,
                    codename=codename,
                )
                group.permissions.add(permission)

class Migration(migrations.Migration):
    dependencies = [
        ("accounts", "0005_create_account_groups"),
        ("accounts", "0004_appuser_accounts_appuser_email_ci_uniq"),
        ("contenttypes", "0002_remove_content_type_name"),
        ("auth", "0012_alter_user_first_name_max_length"),
        ("skills", "0002_alter_skill_badge"),
        ("lessons", "0001_initial"),
        ("schools", "0003_alter_school_is_verified"),
    ]

    operations = [
        migrations.RunPython(
            code = create_groups_and_assign_permissions,
            reverse_code= migrations.RunPython.noop,
        ),
    ]
