from django.urls import path
from .views import *

app_name = 'my_admin'

urlpatterns = [
    # URLs pour Shopper
    path('', auth_login, name='auth_login'),
    path('auth_logout/', auth_logout, name='auth_logout'),
    path('registration/', auth_registration, name='auth_register'),
    
    path('home/', dash, name='home'),
    
    path('shoppers/', shopper_list, name='shopper_list'),
    path('shoppers/<int:pk>/', shopper_detail, name='shopper_detail'),
    path('shoppers/add/', shopper_add, name='shopper_add'),
    path('shoppers/edit/<int:pk>/', shopper_edit, name='shopper_edit'),
    path('shoppers/delete/<int:pk>/', shopper_delete, name='shopper_delete'),
    
    # URLs pour Collection
    path('collections/', collection_list, name='collection_list'),
    path('collections/add/', collection_add, name='collection_add'),
    path('collections/edit/<int:pk>/', collection_edit, name='collection_edit'),
    path('collections/delete/<int:pk>/', collection_delete, name='collection_delete'),
    path('collections/<int:pk>/', collection_detail, name='collection_detail'),

    # URLs pour Product
    path('products/', product_list, name='product_list'),
    path('products/add/', product_add, name='product_add'),
    path('products/edit/<int:pk>/', product_edit, name='product_edit'),
    path('products/delete/<int:pk>/', product_delete, name='product_delete'),
    path('products/<int:pk>/', product_detail, name='product_detail'),

    # URLs pour Order
    path('orders/', order_list, name='order_list'),
    path('orders/<int:pk>/', order_detail, name='order_detail'),

    # URLs pour Invoice
    path('invoices/', invoice_list, name='invoice_list'),
    path('invoices/<int:pk>/', invoice_detail, name='invoice_detail'),
]
