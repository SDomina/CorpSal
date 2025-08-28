from django.db import migrations

def seed_products(apps, schema_editor):
    Product = apps.get_model('products', 'Product')
    
    # Add dummy products if table is empty
    if not Product.objects.exists():
        Product.objects.create(title="HDD 1TB", quantity=55, price=74.09)
        Product.objects.create(title="SSD 512GB", quantity=25, price=120.50)
        Product.objects.create(title="Keyboard Mechanical", quantity=40, price=45.00)
        Product.objects.create(title="Mouse Wireless", quantity=60, price=25.99)
        Product.objects.create(title="SSD 2TB", quantity=30, price=65.99)

class Migration(migrations.Migration):

    dependencies = [
        ('products', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(seed_products),
    ]
