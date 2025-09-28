from django.db import models
from django.core.exceptions import ValidationError
from django.utils.translation import gettext_lazy as _
from apps.users.models import Shopper

def validate_price(value):
    if value < 0:
        raise ValidationError(_('Le prix ne peut pas être négatif.'))


from django.db import models
from django.core.validators import MinValueValidator

class Collection(models.Model):
    name = models.CharField(max_length=255)
    image = models.ImageField(upload_to='collections/', blank=True, null=True)

    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name = "Collection"
        verbose_name_plural = "Collections"


class Product(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(0)])
    available = models.BooleanField(default=True)
    is_featured = models.BooleanField(default=False)
    image = models.ImageField(upload_to='products/')
    additional_image_1 = models.ImageField(upload_to='products/', blank=True, null=True)
    additional_image_2 = models.ImageField(upload_to='products/', blank=True, null=True)
    collection = models.ForeignKey(Collection, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return self.name

    def get_price_display(self):
        return f"{self.price:.2f} xof"

    def average_rating(self):
        reviews = Review.objects.filter(product=self)
        if reviews.exists():
            return reviews.aggregate(models.Avg('rating'))['rating__avg']
        return 0


    class Meta:
        verbose_name = "Produit"
        verbose_name_plural = "Produits"

class Review(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, verbose_name="Produit")
    user = models.ForeignKey(Shopper, on_delete=models.CASCADE, verbose_name="Utilisateur")
    rating = models.PositiveIntegerField(verbose_name="Évaluation")
    comment = models.TextField(blank=True, verbose_name="Commentaire")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Date de création")

    def __str__(self):
        return f"Review for {self.product.name} by {self.user.username}"

    class Meta:
        verbose_name = "Avis"
        verbose_name_plural = "Avis"
