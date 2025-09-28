from django.urls import path
from . import views

app_name = 'billing'

urlpatterns = [
    path('generate/<int:order_id>/', views.generate_invoice, name='generate_invoice'),
    path('<int:invoice_id>/', views.view_invoice, name='view_invoice'),
]
