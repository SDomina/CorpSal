from django.db import migrations

def create_users(apps, schema_editor):
    CustomUser = apps.get_model('accounts', 'CustomUser')

    if not CustomUser.objects.filter(username='admin').exists():
        CustomUser.objects.create_user(
            username='admin',
            email='admin@example.com',
            password='adminpass',
            role='admin',
            is_staff=True,
            is_superuser=True
        )

    if not CustomUser.objects.filter(username='user').exists():
        CustomUser.objects.create_user(
            username='user',
            email='user@example.com',
            password='userpass',
            role='user',
            is_staff=False,
            is_superuser=False
        )

class Migration(migrations.Migration):

    dependencies = [
        ('accounts', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(create_users),
    ]
