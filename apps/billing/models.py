from django.db import models
from apps.orders.models import Order
from apps.users.models import Shopper


class Invoice(models.Model):
    order = models.OneToOneField(Order, on_delete=models.CASCADE)
    user = models.ForeignKey(Shopper, on_delete=models.CASCADE)
    total_amount = models.DecimalField(max_digits=10, decimal_places=2)
    # Ajoutez d'autres champs pertinents pour la facturation, par exemple :
    invoice_date = models.DateTimeField(auto_now_add=True)
    payment_status = models.CharField(max_length=20, choices=[('Paid', 'Paid'), ('Unpaid', 'Unpaid')], default='Unpaid')

    def __str__(self):
        return f"Invoice #{self.id} for Order #{self.order.id}"
