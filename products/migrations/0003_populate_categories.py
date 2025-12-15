from django.db import migrations

def create_default_categories(apps, schema_editor):
    Category = apps.get_model('products', 'Category')
    categories = [
        'electronics',
        'fashion',
        'home_garden',
        'books',
        'sports',
        'beauty',
        'toys',
    ]
    for cat in categories:
        Category.objects.get_or_create(name=cat)

def remove_categories(apps, schema_editor):
    Category = apps.get_model('products', 'Category')
    Category.objects.all().delete()

class Migration(migrations.Migration):

    dependencies = [
        ('products', '0002_alter_category_name'),
    ]

    operations = [
        migrations.RunPython(create_default_categories, remove_categories),
    ]