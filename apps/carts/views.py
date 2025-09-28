from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.contrib import messages
from apps.products.models import *
from apps.carts.models import *
import logging

logger = logging.getLogger(__name__)

@login_required(login_url='users:login')
def view_cart(request):
    # Récupérer le panier non commandé pour l'utilisateur
    cart = Cart.objects.filter(user=request.user, status='not_ordered').first()
    
    # Si aucun panier non commandé n'existe, initialiser cart_items à None
    cart_items = CartItem.objects.filter(cart=cart) if cart else None
    return render(request, 'store/cart.html', {'cart': cart, 'cart_items': cart_items})

@login_required(login_url='users:login')
def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    
    # Récupérer le panier non commandé pour l'utilisateur
    cart = Cart.objects.filter(user=request.user, status='not_ordered').first()

    if cart:
        # Si un panier non commandé existe, ajouter ou mettre à jour l'article
        cart_item, created = CartItem.objects.get_or_create(cart=cart, product=product)
        if not created:
            cart_item.quantity += 1
            cart_item.save()
    else:
        # Si aucun panier non commandé n'existe, créer un nouveau panier et ajouter l'article
        cart = Cart.objects.create(user=request.user, status='not_ordered')
        CartItem.objects.create(cart=cart, product=product, quantity=1)
    
    if request.headers.get('x-requested-with') == 'XMLHttpRequest':
        # Retourner une réponse JSON si la requête est AJAX
        return JsonResponse({
            'cart_total_items': cart.total_items(),
            'cart_total_price': cart.get_total(),
            'message': "Produit ajouté au panier."
        })
    else:
        # Retourner un message d'erreur si la requête n'est pas AJAX
        return JsonResponse({'error': 'Non-AJAX request'}, status=400)

@login_required(login_url='users:login')
def remove_from_cart(request, product_id):
    print(f"Product ID: {product_id}")  # Vérifiez cet ID dans la console
    try:
        product = Product.objects.get(pk=product_id)
    except Product.DoesNotExist:
        messages.error(request, "Ce produit n'existe pas.")
        return redirect('carts:view_cart')
    
    cart = get_object_or_404(Cart, user=request.user, status='not_ordered')

    try:
        cart_item = CartItem.objects.get(cart=cart, product=product)

        if cart_item.quantity > 1:
            # Décrémenter la quantité si elle est supérieure à 1
            cart_item.quantity -= 1
            cart_item.save()
            messages.success(request, f"La quantité de {product.name} a été réduite dans le panier.")
        else:
            # Supprimer l'article si la quantité est 1
            cart_item.delete()
            messages.success(request, f"{product.name} a été retiré du panier.")
    except CartItem.DoesNotExist:
        messages.error(request, f"{product.name} n'est pas dans le panier.")

    return redirect('carts:view_cart')


@login_required(login_url='users:login')
def update_cart_item(request, item_id):
    cart_item = get_object_or_404(CartItem, id=item_id, cart__user=request.user)
    
    if request.method == 'POST':
        new_quantity = int(request.POST.get('quantity', 0))
        
        if new_quantity > 0:
            cart_item.quantity = new_quantity
            cart_item.save()
            messages.success(request, f"La quantité de {cart_item.product.name} a été mise à jour.")
        else:
            cart_item.delete()
            messages.success(request, f"{cart_item.product.name} a été retiré du panier.")
        
    return redirect('carts:view_cart')