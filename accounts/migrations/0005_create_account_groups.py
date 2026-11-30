from django.db import migrations


GROUP_NAMES = ("Learners", "Skill Providers")


def create_account_groups(apps, schema_editor):
    Group = apps.get_model("auth", "Group")
    database = schema_editor.connection.alias
    for name in GROUP_NAMES:
        Group.objects.using(database).get_or_create(name=name)


class Migration(migrations.Migration):
    dependencies = [
        ("accounts", "0004_appuser_accounts_appuser_email_ci_uniq"),
        ("auth", "0012_alter_user_first_name_max_length"),
    ]

    operations = [
        # Keep these groups if this migration is reversed; admins may have
        # customized them or assigned users to them after creation.
        migrations.RunPython(create_account_groups, migrations.RunPython.noop),
    ]
