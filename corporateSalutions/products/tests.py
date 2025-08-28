from django.test import TestCase
from .models import Product
from decimal import Decimal

class ProductModelTest(TestCase):

    def test_total_price_with_vat(self):
        product = Product.objects.create(title="Test", quantity=10, price=5.0)
        total = product.total_price_with_vat(vat_rate=0.2)  # 20% VAT
        self.assertEqual(total, Decimal('60.0'))  # 10*5=50, 50*1.2=60
