"""
URL configuration for alpha project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('apps.store.urls')),
    path('signup/', include('apps.users.urls')),
    path('carts/', include('apps.carts.urls', namespace='carts')),
    path('orders/', include('apps.orders.urls', namespace='orders')),
    path('dash/', include('apps.my_admin.urls', namespace='my_admin')),
    path('invoices/', include('apps.billing.urls', namespace='billing')),  
    path('products/', include('apps.products.urls', namespace='products')),
    path('deliveries/', include('apps.deliveries.urls', namespace='deliveries')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

# Serve static and media files during development (only)
if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
