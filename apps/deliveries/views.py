from django.shortcuts import get_object_or_404, render, redirect
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.contrib import messages
from apps.orders.models import *
from apps.carts.models import *
from .models import *

@login_required(login_url='users:login')
def add_address(request):
    if request.method == 'POST':
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        street = request.POST.get('street')
        city = request.POST.get('city')
        country = request.POST.get('country')
        phone_number = request.POST.get('phone_number')
        note = request.POST.get('note')

        # Vérifier si les informations du Shopper existent déjà
        shopper = request.user

        # Mettre à jour les champs first_name et last_name s'ils ne sont pas déjà définis
        if not shopper.first_name and not shopper.last_name:
            shopper.first_name = first_name
            shopper.last_name = last_name
            shopper.full_name = f"{first_name} {last_name}"  # Combiner les deux pour le full_name
            shopper.phone_number = phone_number
            shopper.save()

        # Créer l'adresse de livraison
        Address.objects.create(
            user=shopper,
            street=street,
            city=city,
            country=country
        )

        # Mettre à jour la note de la commande la plus récente avec le statut 'pending'
        try:
            # Récupérer la commande la plus récente avec le statut 'pending'
            order = Order.objects.filter(user=shopper, status='pending').latest('created_at')
            order.note = note
            order.save()

            # Récupérer le panier associé à cette commande et marquer le panier comme commandé
            cart = Cart.objects.get(user=shopper, status='not_ordered')
            cart.status = 'ordered'
            cart.save()
    
        except Order.DoesNotExist:
            messages.error(request, "Aucune commande en cours trouvée.")
            return redirect('store:home')  # Rediriger vers la page d'accueil si aucune commande en cours

        messages.success(request, "Adresse ajoutée et commande mise à jour avec succès.")
        return redirect('store:home')  # Rediriger vers la page d'accueil après la soumission
    else:
        return render(request, 'shopper/add_address.html')

@login_required(login_url='users:user_login')
def address_list(request):
    addresses = Address.objects.filter(user=request.user)
    return render(request, 'shopper/address_list.html', {'addresses': addresses})

@login_required(login_url='users:login')
def address_detail(request, pk):
    address = get_object_or_404(Address, pk=pk, user=request.user)
    return render(request, 'shopper/address_detail.html', {'address': address})
