from django.contrib import admin
from .models import Category, Cake, Cart, CartItem, Order, OrderItem


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):

    list_display = ['id', 'name']

    search_fields = ['name']


@admin.register(Cake)
class CakeAdmin(admin.ModelAdmin):

    list_display = [
        'id',
        'name',
        'category',
        'price',
        'original_price',
        'weight',
        'rating',
        'reviews',
        'available'
    ]

    list_filter = ['category', 'available']

    search_fields = ['name']

    prepopulated_fields = {"slug": ("name",)}


@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):

    list_display = ['id', 'user']


@admin.register(CartItem)
class CartItemAdmin(admin.ModelAdmin):

    list_display = ['id', 'cart', 'cake', 'quantity']


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):

    list_display = ['id', 'user', 'total', 'paid', 'created_at']

    list_filter = ['paid', 'created_at']

    search_fields = ['user__username']


@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):

    list_display = ['id', 'order', 'cake', 'quantity', 'price']