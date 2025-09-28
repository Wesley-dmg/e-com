from django.contrib.auth.backends import ModelBackend
from .models import Shopper

class PhoneNumberBackend(ModelBackend):
    def authenticate(self, request, phone_number=None, password=None, **kwargs):
        try:
            user = Shopper.objects.get(phone_number=phone_number)
            if user.check_password(password):
                return user
        except Shopper.DoesNotExist:
            return None

    def get_user(self, user_id):
        try:
            return Shopper.objects.get(pk=user_id)
        except Shopper.DoesNotExist:
            return None
