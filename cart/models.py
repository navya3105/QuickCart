from django.db import models
from django.contrib.auth.models import User
from products.models import Product
# Create your models here.
class Cart(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    product=models.ForeignKey(Product,on_delete=models.CASCADE)
    quantity=models.PositiveIntegerField(default=1)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
def __str__(self):
        return f"{self.user.username} - {self.product.name} (x{self.quantity})"
    
class Meta:
        unique_together = ('user', 'product')  # Prevent duplicate cart items
        ordering = ['-created_at']

        