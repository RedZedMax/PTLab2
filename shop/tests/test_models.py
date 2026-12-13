from django.test import TestCase
from shop.models import Product, Purchase, CartItem
from datetime import datetime

class ProductTestCase(TestCase):
    def setUp(self):
        Product.objects.create(name="book", price="740")
        Product.objects.create(name="pencil", price="50")

    def test_correctness_types(self):                   
        self.assertIsInstance(Product.objects.get(name="book").name, str)
        self.assertIsInstance(Product.objects.get(name="book").price, int)
        self.assertIsInstance(Product.objects.get(name="pencil").name, str)
        self.assertIsInstance(Product.objects.get(name="pencil").price, int)        

    def test_correctness_data(self):
        self.assertTrue(Product.objects.get(name="book").price == 740)
        self.assertTrue(Product.objects.get(name="pencil").price == 50)


class PurchaseTestCase(TestCase):
    def setUp(self):
        self.product_book = Product.objects.create(name="book", price=740)
        self.datetime = datetime.now()
        Purchase.objects.create(product=self.product_book,
                                person="Ivanov",
                                address="Svetlaya St.")

    def test_correctness_types(self):
        self.assertIsInstance(Purchase.objects.get(product=self.product_book).person, str)
        self.assertIsInstance(Purchase.objects.get(product=self.product_book).address, str)
        self.assertIsInstance(Purchase.objects.get(product=self.product_book).date, datetime)

    def test_correctness_data(self):
        self.assertTrue(Purchase.objects.get(product=self.product_book).person == "Ivanov")
        self.assertTrue(Purchase.objects.get(product=self.product_book).address == "Svetlaya St.")
        self.assertTrue(Purchase.objects.get(product=self.product_book).date.replace(microsecond=0) == \
            self.datetime.replace(microsecond=0))

#---***---***---           
class CartItemTestCase(TestCase):
    def setUp(self):
        self.product = Product.objects.create(name="Виски", price="1000")

        self.cart_item = CartItem.objects.create(
            product=self.product, 
            quantity=2, 
            session_key="test_session_key"
        )

    def test_correctness_types(self):
        item_from_db = CartItem.objects.get(id=self.cart_item.id)
        self.assertIsInstance(item_from_db.product, Product)
        
        self.assertIsInstance(item_from_db.session_key, str)
        
        self.assertIsInstance(item_from_db.quantity, int)

    def test_correctness_data(self):
        item_from_db = CartItem.objects.get(id=self.cart_item.id)
        self.assertTrue(item_from_db.quantity == 2)
        
        self.assertTrue(item_from_db.total_price == 2000)
        
        self.assertTrue(str(item_from_db) == "Виски x 2")

