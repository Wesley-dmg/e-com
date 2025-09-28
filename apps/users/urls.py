from django.urls import path
from .views import *

app_name = 'users'

urlpatterns = [
    # path('dash', auth_login, name='auth_login'),
    # path('registration', auth_registration, name='auth_register'),
    path('', user_signup, name='signup'),
    path('login/', user_login, name='login'),
    path('logout/', shopper_logout, name='shopper_logout'),
    path('reset_password/', CustomPasswordResetView, name='reset_password'),
]
