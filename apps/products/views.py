from django.shortcuts import render, redirect, get_object_or_404
from django.core.paginator import Paginator
from django.contrib import messages
from django.http import HttpResponse
from apps.products.utils import *
from django.db.models import Q
from .models import *

# Vues pour Collection (acheteurs)
def collection_list(request):
    collections = Collection.objects.all()
    return render(request, 'products/collection_list.html', {'collections': collections})

def collection_detail(request, pk):
    collection = get_object_or_404(Collection, pk=pk)
    products = Product.objects.filter(collection=collection)
    return render(request, 'products/collection_detail.html', {'collection': collection, 'products': products})

# Vues pour Product (acheteurs)
def product_list(request):
    # Récupérer les collections pour les filtres
    collections = Collection.objects.all()

    # Initialiser les produits
    products = Product.objects.all()

    # Filtrage par collection
    collection_id = request.GET.get('collection')
    if collection_id and collection_id != 'None':
        try:
            collection_id = int(collection_id)
            products = products.filter(collection_id=collection_id)
        except ValueError:
            pass  # Ignore invalid collection ID

    # Recherche de produits
    search_query = request.GET.get('search')
    if search_query and search_query != 'None':
        products = products.filter(Q(name__icontains=search_query) | Q(description__icontains=search_query))

    # Filtrage par prix
    min_price = request.GET.get('min_price')
    max_price = request.GET.get('max_price')
    if min_price and min_price != 'None' and max_price and max_price != 'None':
        try:
            min_price = float(min_price)
            max_price = float(max_price)
            products = products.filter(price__gte=min_price, price__lte=max_price)
        except ValueError:
            pass  # Ignore invalid price filter

    # Tri des produits
    sort_by = request.GET.get('sort_by')
    if sort_by == 'price_asc':
        products = products.order_by('price')
    elif sort_by == 'price_desc':
        products = products.order_by('-price')
    else:
        products = products.order_by('id')

    # Pagination
    paginator = Paginator(products, 12)  # 12 produits par page
    page_number = request.GET.get('page')
    try:
        page_number = int(page_number)
    except (ValueError, TypeError):
        page_number = 1
    page_obj = paginator.get_page(page_number)

    context = {
        'collections': collections,
        'products': page_obj,
        'search_query': search_query,
        'sort_by': sort_by,
        'min_price': min_price,
        'max_price': max_price,
        'collection_id': collection_id,
        'page_obj': page_obj,
    }
    return render(request, 'store/shop.html', context)


def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    return render(request, 'store/product_detail.html', {'product': product})

def product_reviews(request, pk):
    product = get_object_or_404(Product, pk=pk)
    reviews = Review.objects.filter(product=product)
    return render(request, 'products/product_reviews.html', {'product': product, 'reviews': reviews})

def add_review(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        rating = request.POST.get('rating')
        comment = request.POST.get('comment')
        user = request.user

        # Validation des données d'avis
        if not rating or not comment:
            messages.error(request, 'Veuillez remplir tous les champs.')
        else:
            Review.objects.create(product=product, user=user, rating=rating, comment=comment)
            messages.success(request, 'Votre avis a été ajouté avec succès.')
        return redirect('products:product_reviews', pk=pk)

    return render(request, 'products/add_review.html', {'product': product})

def products_by_collection(request, collection_id):
     # Récupérer la collection par ID (pour vérifier si elle existe)
    collection = get_object_or_404(Collection, id=collection_id)
    
    # Filtrer les produits dont la clé étrangère 'collection' correspond à 'collection_id'
    products = Product.objects.filter(collection=collection)
    
   
    return render(request, 'store/products_by_collection.html', {'collection': collection, 'products': products})
