from django.test import TestCase
from rest_framework.test import APITestCase
from rest_framework import status
from django.urls import reverse
from .models import Cart, Product

class cartViewTests(APITestCase):
    def setUp(self):
        self.product = Product.objects.create(name='Product1', price=10)
        # self.cart = Cart.objects.create(items={})
        self.url = reverse('cart')

    def test_add_product_to_cart(self):
        response = self.client.post(self.url, {"product_name": "Product1", "quantity": 2}, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn("Product1", response.data["items"])
        self.assertEqual(response.data["items"]["Product1"], 2)
