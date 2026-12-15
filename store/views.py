from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.models import User
from django.contrib import messages
from django.http import JsonResponse, HttpResponse
from django.templatetags.static import static
from datetime import date

from .models import Cake, Cart, CartItem, Order, OrderItem, Category


# =========================
# HOME
# =========================
def home(request):
    cakes = Cake.objects.all()
    return render(request, "home.html", {"cakes": cakes})


# =========================
# SEARCH
# =========================
def search_cakes(request):
    q = request.GET.get("q", "")
    cakes = Cake.objects.filter(name__icontains=q)

    data = []
    for c in cakes:
        data.append({
            "id": c.id,
            "name": c.name,
            "price": str(c.price),
            "image": static(c.image.name) if c.image else ""
        })

    return JsonResponse(data, safe=False)


def search_suggestions(request):
    return JsonResponse([])


# =========================
# PRODUCT
# =========================
def product_detail(request, id):
    product = get_object_or_404(Cake, id=id)
    return render(request, "product_detail.html", {"product": product})


def product_detail_slug(request, slug):
    product = get_object_or_404(Cake, slug=slug)
    return render(request, "product_detail.html", {"product": product})


# =========================
# CART
# =========================
def cart(request):
    if not request.user.is_authenticated:
        return redirect("/login/")

    cart, _ = Cart.objects.get_or_create(user=request.user)
    items = CartItem.objects.filter(cart=cart).select_related("cake", "cake__category")
    total = sum((item.cake.price * item.quantity for item in items), 0)
    delivery = 0 if total >= 500 else 50
    grand_total = total + delivery

    return render(request, "cart.html", {
        "items": items,
        "total": total,
        "delivery": delivery,
        "grand_total": grand_total,
    })


def add_cart(request, id):
    if not request.user.is_authenticated:
        return redirect("/login/")

    cake = get_object_or_404(Cake, id=id)
    cart, _ = Cart.objects.get_or_create(user=request.user)

    item, created = CartItem.objects.get_or_create(cart=cart, cake=cake)
    if not created:
        item.quantity += 1
    item.save()

    return redirect("/")


# =========================
# AUTH SYSTEM
# =========================
def login_view(request):

    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect("/")
        else:
            return render(request, "login.html", {
                "error": "Invalid username or password"
            })

    return render(request, "login.html")


def signup(request):

    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")
        confirm = request.POST.get("confirm_password")

        if password != confirm:
            return render(request, "signup.html", {
                "error": "Passwords do not match"
            })

        if User.objects.filter(username=username).exists():
            return render(request, "signup.html", {
                "error": "Username already exists"
            })

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        login(request, user)
        return redirect("/")

    return render(request, "signup.html")


def logout_view(request):
    logout(request)
    return redirect("/")


def profile(request): return render(request, "profile.html")
def contact(request): return render(request, "contact.html")


# =========================
# BASIC SAFE FUNCTIONS
# =========================
def category_products(request, category_id):
    cakes = Cake.objects.filter(category_id=category_id)
    return render(request, "home.html", {"cakes": cakes})


def checkout(request):
    if not request.user.is_authenticated:
        return redirect("/login/")

    cart, _ = Cart.objects.get_or_create(user=request.user)
    items = CartItem.objects.filter(cart=cart).select_related("cake", "cake__category")
    total = sum((item.cake.price * item.quantity for item in items), 0)
    delivery = 0 if total >= 500 else 50
    grand_total = total + delivery

    return render(request, "checkout.html", {
        "items": items,
        "total": total,
        "delivery": delivery,
        "grand_total": grand_total,
    })


def success(request):
    return render(request, "success.html")


# =========================
# SAFE FALLBACKS
# =========================
def add_cart_quantity(request, id, quantity): return redirect("/cart")
def update_cart_item(request, id): return redirect("/cart")
def remove_item(request, id): return redirect("/cart")
def increase_qty(request, id): return redirect("/cart")
def decrease_qty(request, id): return redirect("/cart")


def get_cart_count(request):
    if request.user.is_authenticated:
        cart, _ = Cart.objects.get_or_create(user=request.user)
        count = sum([i.quantity for i in cart.items.all()])
        return JsonResponse({"count": count})
    return JsonResponse({"count": 0})


def save_for_later(request, id): return redirect("/cart")

def apply_promo(request): return JsonResponse({"success": True})
def validate_checkout(request): return JsonResponse({"valid": True})

def order_history(request): return render(request, "order_history.html")
def order_detail(request, id): return render(request, "order_detail.html")
def track_order(request, id): return render(request, "track_order.html")
def cancel_order(request, id): return redirect("/")
def download_invoice(request, id): return HttpResponse("invoice")

def edit_profile(request): return render(request, "edit_profile.html")
def manage_addresses(request): return render(request, "addresses.html")
def add_address(request): return render(request, "add_address.html")
def edit_address(request, id): return render(request, "edit_address.html")
def delete_address(request, id): return redirect("/")

def wishlist(request): return render(request, "wishlist.html")
def add_to_wishlist(request, id): return JsonResponse({"success": True})
def remove_from_wishlist(request, id): return JsonResponse({"success": True})

def api_cart(request): return JsonResponse({"cart": []})
def api_add_to_cart(request): return JsonResponse({"success": True})
def api_update_cart(request): return JsonResponse({"success": True})
def api_remove_from_cart(request): return JsonResponse({"success": True})

def api_products(request): return JsonResponse([])
def api_product_detail(request, id): return JsonResponse({})
def api_categories(request): return JsonResponse([])
def api_checkout(request): return JsonResponse({"success": True})

def blog_list(request): return render(request, "blog.html")
def blog_detail(request, slug): return render(request, "blog_detail.html")

def offers(request): return render(request, "offers.html")
def offer_detail(request, slug): return render(request, "offer_detail.html")

def add_review(request, product_id): return JsonResponse({"success": True})
def edit_review(request, id): return JsonResponse({"success": True})
def delete_review(request, id): return JsonResponse({"success": True})

def testimonials(request): return render(request, "testimonials.html")
def add_testimonial(request): return JsonResponse({"success": True})

def newsletter_subscribe(request): return JsonResponse({"success": True})
def newsletter_unsubscribe(request): return JsonResponse({"success": True})
def newsletter_confirm(request, token): return HttpResponse("ok")

def sitemap(request): return HttpResponse("<xml></xml>")

def custom_404(request, exception): return render(request, "404.html")
def custom_500(request): return render(request, "500.html")
def custom_403(request, exception): return render(request, "403.html")
def custom_400(request, exception): return render(request, "400.html")