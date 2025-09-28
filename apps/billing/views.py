from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Invoice
from apps.orders.models import Order

@login_required(login_url='users:login')
def generate_invoice(request, order_id):
    order = get_object_or_404(Order, pk=order_id)
    total_amount = sum(item.product.price * item.quantity for item in order.orderitem_set.all())
    invoice, created = Invoice.objects.get_or_create(order=order, user=request.user, defaults={'total_amount': total_amount})

    if created:
        # Message de succès ou autre action si nécessaire
        pass

    return render(request, 'billing/invoice.html', {'invoice': invoice})

@login_required(login_url='users:login')
def view_invoice(request, invoice_id):
    invoice = get_object_or_404(Invoice, pk=invoice_id)
    return render(request, 'billing/invoice.html', {'invoice': invoice})
