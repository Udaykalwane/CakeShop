from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_POST

from .models import Cake, Cart, CartItem


@login_required(login_url="/login/")
@require_POST
def add_cart(request, id):
    cake = get_object_or_404(Cake, pk=id, available=True)
    cart, _ = Cart.objects.get_or_create(user=request.user)
    item, created = CartItem.objects.get_or_create(
        cart=cart,
        cake=cake,
        defaults={"quantity": 1},
    )

    if not created:
        if item.quantity < 20:
            item.quantity += 1
            item.save(update_fields=["quantity"])
        else:
            messages.info(request, "Maximum quantity per cake is 20.")

    if created:
        messages.success(request, f"{cake.name} added to your cart.")
    elif item.quantity <= 20:
        messages.success(request, f"{cake.name} added to your cart.")

    next_url = request.POST.get("next", "")
    if next_url and url_has_allowed_host_and_scheme(
        next_url,
        allowed_hosts={request.get_host()},
        require_https=request.is_secure(),
    ):
        return redirect(next_url)
    return redirect("store:cart")
