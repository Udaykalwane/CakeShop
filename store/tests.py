from django.contrib.auth.models import User
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import RequestFactory, TestCase
from django.urls import reverse

from .context_processors import cart_count
from .models import Cake, Cart, CartItem, Category


class CartBehaviorTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="cart-user", password="SafePassword123")
        self.category = Category.objects.create(name="Cakes")
        self.cake = Cake.objects.create(
            name="Chocolate Cake",
            description="Test cake",
            category=self.category,
            price="350.00",
            image=SimpleUploadedFile("cake.jpg", b"test-image", content_type="image/jpeg"),
        )

    def test_cart_badge_counts_units_not_distinct_rows(self):
        cart = Cart.objects.create(user=self.user)
        CartItem.objects.create(cart=cart, cake=self.cake, quantity=3)
        request = RequestFactory().get("/")
        request.user = self.user

        self.assertEqual(cart_count(request)["cart_count"], 3)

    def test_add_to_cart_requires_post(self):
        self.client.force_login(self.user)
        response = self.client.get(reverse("store:add_cart", args=[self.cake.pk]))
        self.assertEqual(response.status_code, 405)

    def test_add_to_cart_caps_quantity_at_twenty(self):
        cart = Cart.objects.create(user=self.user)
        item = CartItem.objects.create(cart=cart, cake=self.cake, quantity=20)
        self.client.force_login(self.user)

        response = self.client.post(reverse("store:add_cart", args=[self.cake.pk]))
        item.refresh_from_db()

        self.assertEqual(response.status_code, 302)
        self.assertEqual(item.quantity, 20)

    def test_add_to_cart_rejects_external_next_redirect(self):
        self.client.force_login(self.user)
        response = self.client.post(
            reverse("store:add_cart", args=[self.cake.pk]),
            {"next": "https://example.org/"},
        )
        self.assertRedirects(response, reverse("store:cart"))

    def test_add_to_cart_creates_one_item(self):
        self.client.force_login(self.user)
        response = self.client.post(reverse("store:add_cart", args=[self.cake.pk]))
        self.assertEqual(response.status_code, 302)
        self.assertEqual(CartItem.objects.filter(cart__user=self.user, cake=self.cake).count(), 1)
