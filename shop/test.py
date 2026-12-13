from django.test import TestCase
from .models import Product, CartItem

class CartTest(TestCase):
    def setUp(self):
        self.product = Product.objects.create(name="Тест", price=100)

    def test_cart_item_creation(self):
        cart_item = CartItem.objects.create(product=self.product, quantity=2, session_key="test_session")
        self.assertEqual(cart_item.total_price, 200)
        self.assertEqual(str(cart_item), "Тест x 2")