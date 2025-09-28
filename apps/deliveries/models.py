from django.db import models
from apps.users.models import Shopper

class Address(models.Model):
    user = models.ForeignKey(Shopper, on_delete=models.CASCADE, related_name='delivery_addresses')
    street = models.CharField(max_length=255)
    city = models.CharField(max_length=100)
    country = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.street}, {self.city}, {self.country}"
