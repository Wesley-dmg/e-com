from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate,logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.hashers import make_password
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib import messages
from .models import *

# Vue pour la connexion
def auth_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, 'Connexion réussie.')
            return redirect('my_admin:home')
        else:
            messages.error(request, "Nom d'utilisateur ou mot de passe invalide.")

    context={'dash': "dash"}
    return render(request, 'users/auth-login.html', context)

# Vue pour l'inscription admin
def auth_registration(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')
        
        if password1 != password2:
            messages.error(request, 'Les mots de passe ne correspondent pas.')
            return render(request, 'users/auth-register.html')
        
        if User.objects.filter(username=username).exists():
            messages.error(request, "Le nom d'utilisateur existe déjà.")
            return render(request, 'users/auth-register.html')
        
        if User.objects.filter(email=email).exists():
            messages.error(request, "L'adresse e-mail existe déjà.")
            return render(request, 'users/auth-register.html')
        
        user = User.objects.create(
            username=username,
            email=email,
            password=make_password(password1)
        )
        login(request, user)
        messages.success(request, 'Inscription réussie.')
        return redirect('users:login')
    
    context={'daash': "dash"}
    return render(request, 'users/auth-register.html', context)

@login_required(login_url='my_admin:auth_login')
def auth_logout(request):
    logout(request)
    return redirect('my_admin:auth_login')

# Vues pour Shopper
@login_required(login_url='my_admin:auth_login')
def shopper_list(request):
    shoppers = Shopper.objects.all()
    
    context={'shoppers': shoppers}
    
    return render(request, 'my_admin/shopper_list.html', context)

@login_required(login_url='my_admin:auth_login')
def shopper_detail(request, pk):
    shopper = get_object_or_404(Shopper, pk=pk)
    return render(request, 'admin/shopper_detail.html', {'shopper': shopper})

@login_required(login_url='my_admin:auth_login')
def shopper_add(request):
    if request.method == 'POST':
        username = request.POST['username']
        phone_number = request.POST['phone_number']
        email = request.POST.get('email', '')
        full_name = request.POST.get('full_name', '')
        password = request.POST['password']
        confirm_password = request.POST['confirm_password']

        if password != confirm_password:
            messages.error(request, "Les mots de passe ne correspondent pas.")
            return render(request, 'my_admin/shopper_form.html')

        Shopper.objects.create_user(username=username, phone_number=phone_number, email=email, full_name=full_name, password=password)
        messages.success(request, 'Le shopper a été créé avec succès.')
        return redirect('my_admin:shopper_list')

    return render(request, 'my_admin/shopper_form.html')

@login_required(login_url='my_admin:auth_login')
def shopper_edit(request, pk):
    shopper = get_object_or_404(Shopper, pk=pk)
    if request.method == 'POST':
        shopper.username = request.POST['username']
        shopper.phone_number = request.POST['phone_number']
        shopper.email = request.POST.get('email', '')
        shopper.full_name = request.POST.get('full_name', '')

        if request.POST['password']:
            if request.POST['password'] != request.POST['confirm_password']:
                messages.error(request, "Les mots de passe ne correspondent pas.")
                return render(request, 'my_admin/shopper_edit.html', {'shopper': shopper})
            shopper.set_password(request.POST['password'])

        shopper.save()
        messages.success(request, 'Les informations du shopper ont été mises à jour avec succès.')
        return redirect('my_admin:shopper_list')

    return render(request, 'my_admin/shopper_edit.html', {'shopper': shopper})

@login_required(login_url='my_admin:auth_login')
def shopper_delete(request, pk):
    shopper = get_object_or_404(Shopper, pk=pk)
    if request.method == 'POST':
        shopper.delete()
        messages.success(request, 'Le shopper a été supprimé avec succès.')
        return redirect('my_admin:shopper_list')
    
    return render(request, 'my_admin/shopper_confirm_delete.html', {'shopper': shopper})


# Vues pour admin home
@login_required(login_url='my_admin:auth_login')
def dash(request):
    
    context={'daash': "dash"}
    return render(request, 'my_admin/index.html', context)

# Vues pour admin coections
@login_required(login_url='my_admin:auth_login')
def collection_list(request):
    collections = Collection.objects.all()
    return render(request, 'my_admin/collection_list.html', {'collections': collections})

@login_required(login_url='my_admin:auth_login')
def collection_detail(request, pk):
    collection = get_object_or_404(Collection, pk=pk)
    return render(request, 'my_admin/collection_detail.html', {'collection': collection})

@login_required(login_url='my_admin:auth_login')
def collection_add(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        image = request.FILES.get('image')

        if not name:
            messages.error(request, 'Le nom est requis.')
            return redirect('my_admin:collection_add')

        collection = Collection.objects.create(name=name, image=image)
        messages.success(request, 'Collection ajoutée avec succès.')
        return redirect('my_admin:collection_list')

    return render(request, 'my_admin/collection_add.html')

@login_required(login_url='my_admin:auth_login')
def collection_edit(request, pk):
    collection = get_object_or_404(Collection, pk=pk)
    if request.method == 'POST':
        collection.name = request.POST.get('name')
        if 'image' in request.FILES:
            collection.image = request.FILES['image']
        collection.save()
        messages.success(request, 'Collection mise à jour avec succès.')
        return redirect('my_admin:collection_list')

    return render(request, 'my_admin/collection_edit.html', {'collection': collection})

@login_required(login_url='my_admin:auth_login')
def collection_delete(request, pk):
    collection = get_object_or_404(Collection, pk=pk)
    if request.method == 'POST':
        collection.delete()
        messages.success(request, 'Collection supprimée avec succès.')
        return redirect('my_admin:collection_list')

    return render(request, 'my_admin/collection_confirm_delete.html', {'collection': collection})

@login_required(login_url='my_admin:auth_login')
def product_list(request):
    products = Product.objects.all()
    return render(request, 'my_admin/product_list.html', {'products': products})

@login_required(login_url='my_admin:auth_login')
def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    return render(request, 'my_admin/product_detail.html', {'product': product})

@login_required(login_url='my_admin:auth_login')
def product_add(request):
    collections = Collection.objects.all()
    if request.method == 'POST':
        name = request.POST.get('name')
        description = request.POST.get('description')
        price = request.POST.get('price')
        available = request.POST.get('available') == 'on'
        is_featured = request.POST.get('is_featured') == 'on'
        image = request.FILES.get('image')
        additional_image_1 = request.FILES.get('additional_image_1')
        additional_image_2 = request.FILES.get('additional_image_2')
        collection_id = request.POST.get('collection')

        if not name or not price or not image:
            messages.error(request, 'Tous les champs requis doivent être remplis.')
            return redirect('my_admin:product_add')

        collection = get_object_or_404(Collection, id=collection_id) if collection_id else None

        product = Product.objects.create(
            name=name,
            description=description,
            price=price,
            available=available,
            is_featured=is_featured,
            image=image,
            additional_image_1=additional_image_1,
            additional_image_2=additional_image_2,
            collection=collection
        )
        messages.success(request, 'Produit ajouté avec succès.')
        return redirect('my_admin:product_list')
    
    return render(request, 'my_admin/product_add.html', {'collections': collections})

@login_required(login_url='my_admin:auth_login')
def product_edit(request, pk):
    product = get_object_or_404(Product, pk=pk)
    collections = Collection.objects.all()
    if request.method == 'POST':
        product.name = request.POST.get('name')
        product.description = request.POST.get('description')
        product.price = request.POST.get('price')
        product.available = request.POST.get('available') == 'on'
        product.is_featured = request.POST.get('is_featured') == 'on'
        if 'image' in request.FILES:
            product.image = request.FILES['image']
        if 'additional_image_1' in request.FILES:
            product.additional_image_1 = request.FILES['additional_image_1']
        if 'additional_image_2' in request.FILES:
            product.additional_image_2 = request.FILES['additional_image_2']
        collection_id = request.POST.get('collection')
        product.collection = get_object_or_404(Collection, id=collection_id) if collection_id else None

        product.save()
        messages.success(request, 'Produit mis à jour avec succès.')
        return redirect('my_admin:product_list')

    return render(request, 'my_admin/product_edit.html', {'product': product, 'collections': collections})

@login_required(login_url='my_admin:auth_login')
def product_delete(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        product.delete()
        messages.success(request, 'Produit supprimé avec succès.')
        return redirect('my_admin:product_list')

    return render(request, 'admin/product_confirm_delete.html', {'product': product})

@login_required(login_url='my_admin:auth_login')
def toggle_available(request, pk):
    product = get_object_or_404(Product, pk=pk)
    product.available = not product.available
    product.save()
    messages.success(request, 'Disponibilité du produit mise à jour.')
    return redirect('admin:product_list')

@login_required(login_url='my_admin:auth_login')
def toggle_featured(request, pk):
    product = get_object_or_404(Product, pk=pk)
    product.is_featured = not product.is_featured
    product.save()
    messages.success(request, 'Statut en vedette du produit mis à jour.')
    return redirect('my_admin:product_list')

# Vues pour Order
@login_required(login_url='my_admin:auth_login')
def order_list(request):
    orders = Order.objects.all().order_by('-created_at')
    return render(request, 'my_admin/order_list.html', {'orders': orders})

@login_required(login_url='my_admin:auth_login')
def order_detail(request, pk):
    order = get_object_or_404(Order, pk=pk)
    order_items = OrderItem.objects.filter(order=order)
    return render(request, 'my_admin/order_detail.html', {'order': order, 'order_items': order_items})

# Vues pour Invoice
@login_required(login_url='my_admin:auth_login')
def invoice_list(request):
    invoices = Invoice.objects.all()
    return render(request, 'my_admin/invoice_list.html', {'invoices': invoices})

@login_required(login_url='my_admin:auth_login')
def invoice_detail(request, pk):
    invoice = get_object_or_404(Invoice, pk=pk)
    return render(request, 'my_admin/invoice_detail.html', {'invoice': invoice})
