from django.db import models
from django.contrib.auth.models import User
from django.utils.text import slugify


class Category(models.Model):

    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Cake(models.Model):

    name = models.CharField(max_length=200)

    description = models.TextField(blank=True)

    category = models.ForeignKey(Category, on_delete=models.CASCADE)

    price = models.DecimalField(max_digits=8, decimal_places=2)

    original_price = models.DecimalField(max_digits=8, decimal_places=2, null=True, blank=True)

    weight = models.CharField(max_length=20, default="500g")

    rating = models.FloatField(default=4.0)

    reviews = models.IntegerField(default=0)

    image = models.ImageField(upload_to="cakes")

    slug = models.SlugField(unique=True, blank=True, null=True)

    available = models.BooleanField(default=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class Cart(models.Model):

    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)

    def __str__(self):
        return f"Cart - {self.user}"


class CartItem(models.Model):

    cart = models.ForeignKey(Cart, on_delete=models.CASCADE, related_name='items')

    cake = models.ForeignKey(Cake, on_delete=models.CASCADE)

    quantity = models.IntegerField(default=1)

    def __str__(self):
        return f"{self.cake.name} x {self.quantity}"


class Order(models.Model):

    user = models.ForeignKey(User, on_delete=models.CASCADE)

    address = models.TextField()

    phone = models.CharField(max_length=15)

    total = models.DecimalField(max_digits=10, decimal_places=2)

    paid = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Order {self.id} - {self.user}"


class OrderItem(models.Model):

    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items')

    cake = models.ForeignKey(Cake, on_delete=models.CASCADE)

    quantity = models.IntegerField()

    price = models.DecimalField(max_digits=8, decimal_places=2)

    def __str__(self):
        return f"{self.cake.name} x {self.quantity}"