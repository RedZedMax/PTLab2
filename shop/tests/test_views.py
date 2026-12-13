from django.test import TestCase, Client
from shop.views import PurchaseCreate

from shop.models import Product, CartItem 


class PurchaseCreateTestCase(TestCase):
    def setUp(self):
        self.client = Client()

    def test_webpage_accessibility(self):
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
#---***---***---

class AddToCartTestCase(TestCase):
    def setUp(self):
        self.client = Client()
        self.product = Product.objects.create(name="Пиво", price=200)
        self.url = f'/add/{self.product.id}/' 

    def test_correctness_types(self):
        self.client.get(self.url)
        session_key = self.client.session.session_key
        item = CartItem.objects.get(session_key=session_key)
        
        self.assertIsInstance(item.product, Product)
        self.assertIsInstance(item.quantity, int)

    def test_correctness_data(self):
        self.client.get(self.url)
        session_key = self.client.session.session_key
        
        item = CartItem.objects.get(session_key=session_key, product=self.product)
        self.assertTrue(item.quantity == 1)
        
        self.client.get(self.url)
        item.refresh_from_db() 
        
        self.assertTrue(item.quantity == 2)
        self.assertTrue(CartItem.objects.count() == 1)
        

class CartViewTestCase(TestCase):
    def setUp(self):
        self.client = Client()
        self.product1 = Product.objects.create(name="Виски", price="1000")
        self.product2 = Product.objects.create(name="Пиво", price="200")
        
    def test_webpage_accessibility(self):
        response = self.client.get('/cart/')
        self.assertEqual(response.status_code, 200)

    def test_correctness_types(self):
        response = self.client.get('/cart/')
        
        self.assertIsInstance(response.context['total_quantity'], int)
        
        self.assertIsInstance(response.context['total_price'], (int, float))


    def test_correctness_data(self):
        self.client.get('/cart/')
        
        session_key = self.client.session.session_key

        CartItem.objects.create(product=self.product1, quantity=2, session_key=session_key)
        CartItem.objects.create(product=self.product2, quantity=3, session_key=session_key)
        
        response = self.client.get('/cart/')
        
        self.assertTrue(response.context['total_quantity'], 5) 
        
        self.assertTrue(response.context['total_price'], 2600)
        
        self.assertTrue(len(response.context['cart_items']), 2)