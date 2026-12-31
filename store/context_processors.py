from .models import Cart, CartItem


def cart_count(request):
    if request.user.is_authenticated:
        cart = Cart.objects.filter(user=request.user).first()
        count = sum(
            CartItem.objects.filter(cart=cart).values_list("quantity", flat=True)
        ) if cart else 0
    else:
        count = 0

    return {"cart_count": count}
