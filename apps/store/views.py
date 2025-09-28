from django.core.paginator import Paginator
from django.shortcuts import render
from django.utils import timezone
from django.db.models import Sum
from apps.products.models import *
from apps.orders.models import *
from datetime import timedelta

def index(request):
    # Récupérer tous les produits et collections
    products = Product.objects.all()
    collections = Collection.objects.all()

     # Appliquer le filtre "Best Seller"
    # Obtenir la date limite pour les nouveaux arrivages
    two_weeks_ago = timezone.now() - timedelta(weeks=2)

    # Appliquer le filtre "New Arrivals"
    filter_criteria = request.GET.get('filter', 'all')
    if filter_criteria == 'new_arrival':
        products = products.filter(date_added__gte=two_weeks_ago)
    elif filter_criteria == 'best_seller':
        # Calculer les produits best-sellers
        orders = OrderItem.objects.filter(order__date__gte=timezone.now() - timedelta(days=90))
        product_sales = orders.values('product').annotate(total_sales=Sum('quantity'))
        top_products = [ps['product'] for ps in product_sales if ps['total_sales'] / OrderItem.objects.count() >= 0.30]
        products = products.filter(id__in=top_products)
    elif filter_criteria == 'hot_sale':
        products = products.filter(is_hot_sale=True)
    elif filter_criteria == 'all':
        products = Product.objects.all()

    
    # Pagination
    paginator = Paginator(products, 8)  # 10 produits par page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    # Context à passer au template
    context = {
        'page_obj': page_obj,
        'collections': collections,
        'filter_criteria': filter_criteria,
    }

    return render(request, 'store/index.html', context)

def about(request):
    return render(request, 'store/about.html')

def contact(request):
    return render(request, 'store/contact.html')