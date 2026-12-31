from django.urls import path

from . import views

app_name = "store_api"

urlpatterns = [
    path("cart/", views.api_cart, name="cart"),
    path("cart/add/", views.api_add_to_cart, name="cart_add"),
    path("cart/update/", views.api_update_cart, name="cart_update"),
    path("cart/remove/", views.api_remove_from_cart, name="cart_remove"),
    path("products/", views.api_products, name="products"),
    path("products/<int:id>/", views.api_product_detail, name="product_detail"),
    path("categories/", views.api_categories, name="categories"),
    path("checkout/", views.api_checkout, name="checkout"),
]
