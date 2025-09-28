from .models import Cart

def cart_context(request):
    cart = None
    if request.user.is_authenticated:
        try:
            cart = Cart.objects.get(user=request.user, status='not_ordered')
        except Cart.DoesNotExist:
            cart = Cart.objects.create(user=request.user)
    return {
        'cart': cart
    }
