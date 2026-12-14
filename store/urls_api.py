from django.urls import path
from . import views

urlpatterns = [
    # Cart API
    path('cart/', views.api_cart, name='api_cart'),
    path('cart/add/', views.api_add_to_cart, name='api_add_to_cart'),
    path('cart/update/', views.api_update_cart, name='api_update_cart'),
    path('cart/remove/', views.api_remove_from_cart, name='api_remove_from_cart'),
    path('cart/clear/', views.api_clear_cart, name='api_clear_cart'),
    
    # Products API
    path('products/', views.api_products, name='api_products'),
    path('products/<int:id>/', views.api_product_detail, name='api_product_detail'),
    path('products/search/', views.api_search_products, name='api_search_products'),
    path('products/category/<int:category_id>/', views.api_products_by_category, name='api_products_by_category'),
    
    # Categories API
    path('categories/', views.api_categories, name='api_categories'),
    path('categories/<int:id>/', views.api_category_detail, name='api_category_detail'),
    
    # Orders API
    path('orders/', views.api_orders, name='api_orders'),
    path('orders/<int:id>/', views.api_order_detail, name='api_order_detail'),
    path('orders/track/<int:id>/', views.api_track_order, name='api_track_order'),
    
    # User API
    path('user/profile/', views.api_user_profile, name='api_user_profile'),
    path('user/addresses/', views_api_user_addresses, name='api_user_addresses'),
    path('user/wishlist/', views.api_user_wishlist, name='api_user_wishlist'),
    
    # Checkout API
    path('checkout/validate/', views.api_validate_checkout, name='api_validate_checkout'),
    path('checkout/calculate/', views.api_calculate_total, name='api_calculate_total'),
    path('checkout/apply-promo/', views.api_apply_promo, name='api_apply_promo'),
]