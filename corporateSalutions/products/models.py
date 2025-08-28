from django.db import models
from decimal import Decimal
from django.contrib.auth import get_user_model
User = get_user_model()

class Product(models.Model):
    title = models.CharField(max_length=255)
    quantity = models.IntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=2)

    def total_price_with_vat(self, vat_rate=None):
        if vat_rate is None:
            from config import VAT_RATE
            vat_rate = VAT_RATE
        # Make sure all numbers are Decimal
        quantity = Decimal(self.quantity)
        price = Decimal(self.price)
        vat_rate = Decimal(str(vat_rate))
        total = quantity * price * (Decimal('1') + vat_rate)
        return total

    def __str__(self):
        return self.title
    
class ProductLog(models.Model):
    ACTION_CHOICES = [
        ('create', 'Created'),
        ('update', 'Updated'),
        ('delete', 'Deleted'),
    ]

    product = models.ForeignKey(Product, on_delete=models.CASCADE, null=True, blank=True)
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    action = models.CharField(max_length=10, choices=[('create','Created'), ('update','Updated'), ('delete','Deleted')])
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user} {self.action} {self.product} at {self.timestamp}"
