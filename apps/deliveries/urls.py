from django.urls import path
from . import views

app_name = 'deliveries'

urlpatterns = [
    path('add/', views.add_address, name='add_address'),
    path('', views.address_list, name='address_list'),
    path('<int:pk>/', views.address_detail, name='address_detail'),
]
