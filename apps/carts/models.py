from django.db import models
from apps.products.models import Product
from apps.users.models import Shopper

class Cart(models.Model):
    STATUT_CHOICES = [
        ('ordered', 'Commandé'),
        ('not_ordered', 'Non commandé'),
    ]
    
    user = models.ForeignKey(Shopper, on_delete=models.CASCADE)
    status = models.CharField(max_length=20, choices=STATUT_CHOICES, default='not_ordered')
    products = models.ManyToManyField(Product, through='CartItem')
    
    def __str__(self):
        return f"Cart of {self.user.username}"

    def total_items(self):
        return sum(item.quantity for item in self.cartitem_set.all())

    def get_subtotal(self):
        # Calcul du sous-total
        return sum(item.get_total_price() for item in self.cartitem_set.all())

    def get_total(self):
        # Calcul du total (peut inclure des taxes ou des frais supplémentaires)
        return self.get_subtotal()
    
class CartItem(models.Model):
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)

    def __str__(self):
        return f"{self.quantity} x {self.product.name} in {self.cart.user.username}'s cart"

    def get_total_price(self):
        return self.product.price * self.quantity
