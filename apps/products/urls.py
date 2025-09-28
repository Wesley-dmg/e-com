from django.urls import path
from . import views

app_name = 'products'

urlpatterns = [
    # URLs pour Collection
    path('collections/', views.collection_list, name='collection_list'),
    path('collections/<int:pk>/', views.collection_detail, name='collection_detail'),
    
    # URL pour afficher les produits d'une collection donnée
    path('collections/<int:collection_id>/products/', views.products_by_collection, name='products_by_collection'),

    # URLs pour Product
    path('', views.product_list, name='shop'),
    path('<int:pk>/', views.product_detail, name='product_detail'),

    # URLs pour Review
    path('<int:pk>/reviews/', views.product_reviews, name='product_reviews'),
    path('<int:pk>/reviews/add/', views.add_review, name='add_review'),
    
    # URLs pour les filtres et recherches
    path('search/', views.search_products, name='product_search'),
    path('filter/price/', views.filter_products_by_price, name='products_by_price'),
    path('filter/availability/', views.filter_products_by_availability, name='available_products'),
    path('products/filter/collection/<int:collection_id>/', views.filter_products_by_collection, name='filter_products_by_collection'),
    path('filter/featured/', views.filter_featured_products, name='featured_products'),
]