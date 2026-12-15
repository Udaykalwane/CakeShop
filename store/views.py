from decimal import Decimal
import re

from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth import views as auth_views
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.db import transaction
from django.http import HttpResponse, HttpResponseNotAllowed, JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.templatetags.static import static
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_POST

from .models import Cake, Cart, CartItem, Order, OrderItem, Category


class SafePasswordResetView(auth_views.PasswordResetView):
    """Show a useful message instead of a server error when email is not configured."""

    def form_valid(self, form):
        try:
            return super().form_valid(form)
        except Exception:
            messages.error(
                self.request,
                "Password reset email could not be sent because email delivery is not configured on this demo.",
            )
            return self.form_invalid(form)


def home(request):
    cakes = Cake.objects.filter(available=True).select_related("category")
    return render(request, "home.html", {"cakes": cakes})


def search_cakes(request):
    q = request.GET.get("q", "").strip()
    cakes = Cake.objects.filter(available=True, name__icontains=q)[:30]
    data = [{
        "id": c.id,
        "name": c.name,
        "price": str(c.price),
        "image": static(c.image.name) if c.image else "",
    } for c in cakes]
    return JsonResponse(data, safe=False)


def search_suggestions(request):
    return JsonResponse([])


def product_detail(request, id):
    product = get_object_or_404(Cake, id=id, available=True)
    return render(request, "product_detail.html", {"product": product})


def product_detail_slug(request, slug):
    product = get_object_or_404(Cake, slug=slug, available=True)
    return render(request, "product_detail.html", {"product": product})


@login_required(login_url="/login/")
def cart(request):
    user_cart, _ = Cart.objects.get_or_create(user=request.user)
    items = list(CartItem.objects.filter(cart=user_cart).select_related("cake", "cake__category"))
    for item in items:
        item.line_total = item.cake.price * item.quantity
    total = sum((item.line_total for item in items), Decimal("0.00"))
    delivery = Decimal("0.00") if total >= Decimal("500.00") else Decimal("50.00")
    return render(request, "cart.html", {
        "items": items,
        "total": total,
        "delivery": delivery,
        "grand_total": total + delivery,
        "item_count": sum(item.quantity for item in items),
    })


@login_required(login_url="/login/")
@require_POST
def add_cart(request, id):
    cake = get_object_or_404(Cake, id=id, available=True)
    user_cart, _ = Cart.objects.get_or_create(user=request.user)
    item, created = CartItem.objects.get_or_create(cart=user_cart, cake=cake)
    if not created:
        item.quantity += 1
        item.save(update_fields=["quantity"])
    messages.success(request, f"{cake.name} added to your cart.")
    return redirect(request.POST.get("next") or "store:cart")


@login_required(login_url="/login/")
@require_POST
def add_cart_quantity(request, id, quantity):
    cake = get_object_or_404(Cake, id=id, available=True)
    user_cart, _ = Cart.objects.get_or_create(user=request.user)
    item, created = CartItem.objects.get_or_create(cart=user_cart, cake=cake, defaults={"quantity": max(1, min(quantity, 20))})
    if not created:
        item.quantity = min(item.quantity + max(1, quantity), 20)
        item.save(update_fields=["quantity"])
    return redirect("store:cart")


@login_required(login_url="/login/")
def _get_user_cart_item(request, id):
    user_cart, _ = Cart.objects.get_or_create(user=request.user)
    return get_object_or_404(CartItem, id=id, cart=user_cart)


@login_required(login_url="/login/")
@require_POST
def update_cart_item(request, id):
    item = _get_user_cart_item(request, id)
    try:
        quantity = int(request.POST.get("quantity", item.quantity))
    except (TypeError, ValueError):
        messages.error(request, "Please enter a valid quantity.")
        return redirect("store:cart")
    if quantity < 1:
        item.delete()
        messages.success(request, "Item removed from your cart.")
    else:
        item.quantity = min(quantity, 20)
        item.save(update_fields=["quantity"])
        messages.success(request, "Cart quantity updated.")
    return redirect("store:cart")


@login_required(login_url="/login/")
@require_POST
def increase_qty(request, id):
    item = _get_user_cart_item(request, id)
    if item.quantity < 20:
        item.quantity += 1
        item.save(update_fields=["quantity"])
    else:
        messages.info(request, "Maximum quantity per cake is 20.")
    return redirect("store:cart")


@login_required(login_url="/login/")
@require_POST
def decrease_qty(request, id):
    item = _get_user_cart_item(request, id)
    if item.quantity > 1:
        item.quantity -= 1
        item.save(update_fields=["quantity"])
    else:
        item.delete()
    return redirect("store:cart")


@login_required(login_url="/login/")
@require_POST
def remove_item(request, id):
    item = _get_user_cart_item(request, id)
    item.delete()
    messages.success(request, "Item removed from your cart.")
    return redirect("store:cart")


def login_view(request):
    if request.user.is_authenticated:
        return redirect("store:home")
    next_url = request.POST.get("next") or request.GET.get("next")
    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        password = request.POST.get("password", "")
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            if next_url and url_has_allowed_host_and_scheme(next_url, allowed_hosts={request.get_host()}, require_https=request.is_secure()):
                return redirect(next_url)
            return redirect("store:home")
        return render(request, "login.html", {"error": "Invalid username or password", "next": next_url})
    return render(request, "login.html", {"next": next_url})


def signup(request):
    if request.user.is_authenticated:
        return redirect("store:home")
    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        email = request.POST.get("email", "").strip()
        password = request.POST.get("password", "")
        confirm = request.POST.get("confirm_password", "")
        if not username or not email or not password:
            error = "Please complete all required fields."
        elif len(username) > 150:
            error = "Username must be 150 characters or fewer."
        elif User.objects.filter(username__iexact=username).exists():
            error = "Username already exists."
        elif User.objects.filter(email__iexact=email).exists():
            error = "An account with this email already exists."
        elif request.POST.get("terms") != "on":
            error = "Please accept the Terms & Conditions to continue."
        elif len(password) < 8:
            error = "Password must contain at least 8 characters."
        elif password != confirm:
            error = "Passwords do not match."
        else:
            user = User.objects.create_user(username=username, email=email, password=password)
            login(request, user)
            return redirect("store:home")
        return render(request, "signup.html", {"error": error})
    return render(request, "signup.html")


@login_required(login_url="/login/")
def logout_view(request):
    if request.method != "POST":
        return HttpResponseNotAllowed(["POST"])
    logout(request)
    return redirect("store:home")


def profile(request):
    return render(request, "profile.html")


def contact(request):
    return render(request, "contact.html")


def category_products(request, category_id):
    cakes = Cake.objects.filter(category_id=category_id, available=True)
    return render(request, "home.html", {"cakes": cakes})


@login_required(login_url="/login/")
def checkout(request):
    user_cart, _ = Cart.objects.get_or_create(user=request.user)
    items = list(CartItem.objects.filter(cart=user_cart).select_related("cake"))
    for item in items:
        item.line_total = item.cake.price * item.quantity
    if not items:
        messages.info(request, "Your cart is empty. Add a cake before checkout.")
        return redirect("store:cart")

    total = sum((item.cake.price * item.quantity for item in items), Decimal("0.00"))
    delivery = Decimal("0.00") if total >= Decimal("500.00") else Decimal("50.00")
    grand_total = total + delivery

    if request.method == "POST":
        address = request.POST.get("address", "").strip()
        phone = re.sub(r"[\s()+-]", "", request.POST.get("phone", ""))
        payment = request.POST.get("payment", "cod")
        if len(address) < 10:
            messages.error(request, "Please enter a complete delivery address.")
        elif not phone.isdigit() or not 10 <= len(phone) <= 15:
            messages.error(request, "Please enter a valid phone number (10–15 digits).")
        elif payment != "cod":
            messages.error(request, "Only Cash on Delivery is available right now.")
        elif any(not item.cake.available for item in items):
            messages.error(request, "One or more cakes are currently unavailable. Please review your cart.")
            return redirect("store:cart")
        else:
            with transaction.atomic():
                order = Order.objects.create(
                    user=request.user,
                    address=address,
                    phone=phone,
                    total=grand_total,
                    paid=False,
                )
                OrderItem.objects.bulk_create([
                    OrderItem(order=order, cake=item.cake, quantity=item.quantity, price=item.cake.price)
                    for item in items
                ])
                CartItem.objects.filter(cart=user_cart).delete()
                request.session["last_order_id"] = order.id
            return redirect("store:success")

    return render(request, "checkout.html", {
        "items": items,
        "total": total,
        "delivery": delivery,
        "grand_total": grand_total,
    })


@login_required(login_url="/login/")
def success(request):
    order_id = request.session.pop("last_order_id", None)
    order = Order.objects.filter(user=request.user, id=order_id).first() if order_id else None
    return render(request, "success.html", {"order": order})


def get_cart_count(request):
    if request.user.is_authenticated:
        user_cart, _ = Cart.objects.get_or_create(user=request.user)
        count = sum(item.quantity for item in user_cart.items.all())
        return JsonResponse({"count": count})
    return JsonResponse({"count": 0})


@login_required(login_url="/login/")
def order_history(request):
    orders = Order.objects.filter(user=request.user).prefetch_related("items__cake").order_by("-created_at")
    return render(request, "order_history.html", {"orders": orders})


@login_required(login_url="/login/")
def order_detail(request, id):
    order = get_object_or_404(Order.objects.prefetch_related("items__cake"), id=id, user=request.user)
    return render(request, "order_detail.html", {"order": order})


# Remaining optional pages/endpoints are kept as placeholders until those features are implemented.
def save_for_later(request, id): return redirect("store:cart")
def apply_promo(request): return JsonResponse({"success": False, "message": "Promo codes are not available yet."})
def validate_checkout(request): return JsonResponse({"valid": False, "message": "Please submit checkout to validate your details."})
def track_order(request, id): return redirect("store:order_detail", id=id)
def cancel_order(request, id): return redirect("store:order_detail", id=id)
def download_invoice(request, id): return HttpResponse("Invoice generation is not available yet.", content_type="text/plain")
def edit_profile(request): return render(request, "edit_profile.html")
def manage_addresses(request): return render(request, "addresses.html")
def add_address(request): return render(request, "add_address.html")
def edit_address(request, id): return render(request, "edit_address.html")
def delete_address(request, id): return redirect("/")
def wishlist(request): return render(request, "wishlist.html")
def add_to_wishlist(request, id): return JsonResponse({"success": False, "message": "Wishlist is not available yet."})
def remove_from_wishlist(request, id): return JsonResponse({"success": False, "message": "Wishlist is not available yet."})
def api_cart(request): return JsonResponse({"cart": []})
def api_add_to_cart(request): return JsonResponse({"success": False}, status=501)
def api_update_cart(request): return JsonResponse({"success": False}, status=501)
def api_remove_from_cart(request): return JsonResponse({"success": False}, status=501)
def api_products(request): return JsonResponse(list(Cake.objects.filter(available=True).values("id", "name", "price", "description")), safe=False)
def api_product_detail(request, id): 
    cake = get_object_or_404(Cake, id=id, available=True)
    return JsonResponse({"id": cake.id, "name": cake.name, "price": str(cake.price), "description": cake.description})
def api_categories(request): return JsonResponse(list(Category.objects.values("id", "name")), safe=False)
def api_checkout(request): return JsonResponse({"success": False, "message": "Use the website checkout page."}, status=501)
def blog_list(request): return render(request, "blog.html")
def blog_detail(request, slug): return render(request, "blog_detail.html")
def offers(request): return render(request, "offers.html")
def offer_detail(request, slug): return render(request, "offer_detail.html")
def add_review(request, product_id): return JsonResponse({"success": False, "message": "Reviews are not available yet."})
def edit_review(request, id): return JsonResponse({"success": False, "message": "Reviews are not available yet."})
def delete_review(request, id): return JsonResponse({"success": False, "message": "Reviews are not available yet."})
def testimonials(request): return render(request, "testimonials.html")
def add_testimonial(request): return JsonResponse({"success": False, "message": "Testimonials are not available yet."})
def newsletter_subscribe(request): return JsonResponse({"success": False, "message": "Newsletter is not available yet."})
def newsletter_unsubscribe(request): return JsonResponse({"success": False, "message": "Newsletter is not available yet."})
def newsletter_confirm(request, token): return HttpResponse("ok")
def sitemap(request): return HttpResponse('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>/</loc></url></urlset>', content_type="application/xml")
def custom_404(request, exception): return render(request, "404.html")
def custom_500(request): return render(request, "500.html")
def custom_403(request, exception): return render(request, "403.html")
def custom_400(request, exception): return render(request, "400.html")
