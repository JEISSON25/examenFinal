from django.test import TestCase
from .models import Libro
# Create your tests here.


class  LibroModelTest(TestCase):
    def setUp(self):
        libro = Libro.objects.create(
        titulo="Libro A", autor="Autor1", isbn="ISBN-A", stock=3
        )
        self.assertEqual(libro.libro, "Libro A")
        self.assertEqual(libro.autor, "Autor1")
        self.assertEqual(libro.isbn, "ISBN-A")
        self.assertEqual(libro.autor, 3)

    def test_libro_delete(self):
        libro = Libro.objects.create(
        titulo="Libro b",
          autor="Autor2", isbn="ISBN-B", stock=6
        )
        libro_id = libro.isbn
        libro.delete()
        with self.assertRaises(Libro.DoesNotExist):
            Libro.objects.get(libro_id=libro_id) 