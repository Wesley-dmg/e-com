from django.db.models import Q
from django.shortcuts import render
from .models import *

def search_products(query):
    """
    Recherche de produits par nom, description ou nom de collection.
    """
    return Product.objects.filter(
        Q(name__icontains=query) |
        Q(description__icontains=query) |
        Q(collection__name__icontains=query)
    )

def filter_products_by_price(min_price=None, max_price=None):
    """
    Filtre les produits par prix minimum et/ou maximum.
    """
    products = Product.objects.all()
    if min_price is not None:
        products = products.filter(price__gte=min_price)
    if max_price is not None:
        products = products.filter(price__lte=max_price)
    return products

def filter_products_by_availability():
    """
    Filtre les produits disponibles.
    """
    return Product.objects.filter(available=True)

def filter_products_by_collection(collection_id):
    """
    Filtre les produits par collection.
    """
    return Product.objects.filter(collection__id=collection_id)

def filter_featured_products():
    """
    Filtre les produits en vedette.
    """
    return Product.objects.filter(is_featured=True)
