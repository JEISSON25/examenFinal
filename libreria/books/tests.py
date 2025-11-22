from urllib import response
from django.test import TestCase
from .models import libro


# Create your tests here.
class SimpleTest(TestCase):
    def setUp(self):
        libro = libro.objects.create(
            titulo="Libro de prueba",
             autor="Author anonimo"
             )
    def test_libro_crear(self):
        libro = libro.objects.get(titulo="Libro de prueba")
        self.assertEqual(libro.autor, "Author anonimo")
        self.assertEqual(response.status_code, 200)

    def test_libro_eliminar(self):    
        libro = libro.objects.get(titulo="Libro de prueba")
        libro.delete()
        with self.assertRaises(libro.DoesNotExist):
            libro.objects.get(titulo="Libro de prueba")
        self.assertEqual(response.status_code, 204)

    def test_negativo(self):
        libro = libro.objects.get(titulo="Libro de prueba")
        self.assertNotEqual(libro.autor, "Author anonimo")
        self.assertNotEqual(response.status_code, 400)

    def test_duplicado(self):
        libro = libro.objects.create(
            titulo="Libro de prueba",
             autor="Author anonimo"
             )
        libros = libro.objects.filter(titulo="Libro de prueba")
        self.assertEqual(libros.count(), 2)
        self.assertEqual(response.status_code, 400)