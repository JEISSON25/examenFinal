from django.test import TestCase
from rest_framework.test import APIClient
from rest_framework import status
from .models import *

class LibrosTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.autor = Autor.objects.create(nombreAT="Gabriel García Márquez")
        self.autor = Autor.objects.create(lpublicados=1)

    def test_libros(self):
        data = {"titulo": "Cien años de soledad", "isbn": "1234567890", "autor": self.autor.id, "stock": 4}
        response = self.client.post("/api/Libros/", data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
