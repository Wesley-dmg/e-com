from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from apps.carts.models import *
from apps.orders.models import *

@login_required(login_url='users:login')
def order_list(request):
    orders = Order.objects.filter(user=request.user)
    return render(request, 'store/checkout.html', {'orders': orders})

@login_required(login_url='users:login')
def order_detail(request, pk):
    order = get_object_or_404(Order, pk=pk, user=request.user)
    return render(request, 'store/checkout.html', {'order': order})

@login_required(login_url='users:login')
def create_order(request):
    # Chercher un panier non commandé pour l'utilisateur
    cart = Cart.objects.filter(user=request.user, status='not_ordered').first()

    if not cart:
        messages.error(request, "Vous n'avez pas de panier en cours.")
        return redirect('carts:view_cart')

    if cart.cartitem_set.count() == 0:
        messages.error(request, "Votre panier est vide.")
        return redirect('carts:view_cart')

    # Créer la commande avec le montant total du panier
    order = Order.objects.create(
        user=request.user,
        total_amount=cart.get_total()  # Assurez-vous que get_total calcule correctement le total
    )

    # Transférer chaque article du panier à la commande
    for cart_item in cart.cartitem_set.all():
        OrderItem.objects.create(
            order=order,
            product=cart_item.product,
            quantity=cart_item.quantity
        )

    messages.success(request, "Votre commande a été créée avec succès.")
    return redirect('orders:order_detail', pk=order.id)

@login_required(login_url='users:login')
def order_history(request):
    orders = Order.objects.filter(user=request.user)
    return render(request, 'store/order_history.html', {'orders': orders})
