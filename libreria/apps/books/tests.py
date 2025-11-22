from django.test import APITestCase
from .models import *
from django.urls import reverse
from rest_framework import status

# Create your tests here.
class BookTest(APITestCase):

    def setUp(self):
        self.url = reverse("book-list")
        self.book = Book.objects.create(title="HabitosAtomicos", author="James", isbn="123456789101", stock= 4)

    def test_crear_libro(self):
        data = {
            "title": "Habitos Atomicos",
            "author": "James ",
            "isbn": "1234567834",
            "stock": 25
        }
        response = self.client.post(self.url, data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_isbnDuplicado(self):
        data = {
            "title": "Habitos Atomicos",
            "author": "James",
            "isbn": "1234567834",
            "stock": 10
        }
        response = self.client.post(self.url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_listaPaginacion(self):
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, 200)
        self.assertIn("resultados", response.data)
        