from django.utils.translation import gettext_lazy as _
from django.contrib.auth.models import AbstractUser
from django.core.validators import RegexValidator
from django.db import models

class Shopper(AbstractUser):
    full_name = models.CharField(max_length=255, blank=True)
    address = models.TextField(blank=True)
    
    phone_number = models.CharField(
        _('phone number'),
        max_length=20,
        unique=True,
        validators=[
            RegexValidator(
                regex=r'^\+?1?\d{9,15}$',
                message=_("Le numéro de téléphone doit être saisi au format : '+999999999'. Jusqu'à 15 chiffres autorisés.")
            )
        ],
        error_messages={
            'unique': _("Un utilisateur avec ce numéro de téléphone existe déjà."),
        },
    )

    def __str__(self):
        return self.username

class PasswordResetRequest(models.Model):
    email = models.EmailField()
    token = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.email

