from rest_framework.test import APITestCase
from rest_framework import status
from datetime import date
from libros.models import libro



libros_url = 'api/libros/'

class LibroAPITestCase(APITestCase):
    def setUp(self):
        self.libro1 = libro.objects.create(
            titulo="Juan pepito",
            autor="jose perez",
            fecha_publicacion=date(1977, 4, 9),
            isbn="12345670",
            stock=10
        )
        self.libro2 = libro.objects.create(
            titulo="cerditos y lobo",
            autor="camilo azul",
            fecha_publicacion=date(1905, 7, 26),
            isbn="5581819987",
            stock=5
        )

    def test_listar_libros(self):
        response = self.client.get(f'/{libros_url}')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 2)

    def test_crear_libro(self):
        nuevo_libro = {
            "titulo": "la luz",
            "autor": "pilar cruz",
            "fecha_publicacion": "2009-04-15",
            "isbn": "518555667",
            "stock": 7
        }
        response = self.client.post(f'/{libros_url}', nuevo_libro, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(libro.objects.count(), 3)
        self.assertEqual(libro.objects.get(id=response.data['id']).titulo, "La Sombra del Viento")


    def test_crear_libro_valido(self):
     response = self.client.post(libros_url,self.valido_libro,format='json')
     self.assertEqual(response.status_code,status.HTTP_201_CREATED)
     self.assertEqual(libro.objects.count(),3)




def test_crear_duplicado_isbn(self):
     duplicado_valido=self.valido_libro.copy()
     duplicado_valido['isbn']=self.libro1.isbn
     response=self.client.post(libros_url,duplicado_valido,format='json')
     self.assertEqual(response.status_code,status.HTTP_400_BAD_REQUEST)
     self.assertIn('isbn',response.data)


def test_validar_stock_negativo(self):
        
        stock_negativo= self.valido_libro.copy()
        stock_negativo [isbn]="12345670"
        stock_negativo['stock']=-5
        response=self.client.post(libros_url,stock_negativo,format='json')
        self.assertEqual(response.status_code,status.HTTP_400_BAD_REQUEST)
        self.assertIn('stock',response.data)
        self.assertEqual(response.data['stock'][0],'El stock no puede ser negativo.')



def test_obetenerlista_pagina(self):
        response=self.client.get(libros_url, format='json')
        self.assertEqual(response.status_code,status.HTTP_200_OK)
        self.assertIn("count",response.data)
        self.assertIn("results",response.data)
        self.assertEqual(response.data['count'],2)
        self.assertEqual(len(response.data['results']),2)


def test_buscar_por_autor(self):
        response=self.client.get(f'{libros_url}?search=jose perez',format='json')
        self.assertEqual(response.status_code,status.HTTP_200_OK)
        self.assertEqual(response.data['count'],1)
        for libro_data in response.data['results']:
            self.assertEqual(libro_data['autor'],'jose perez')



def test_actualizar_libro(self):
        nuevo_titulo = "titulo actualizado"
        put_payload = {
            "titulo": nuevo_titulo,
            "autor": self.libro1.autor,
            "fecha_publicacion": self.libro1.fecha_publicacion,
            "isbn": self.libro1.isbn,
            "stock": self.libro1.stock
        }
        response = self.client.put(self.libro1_url, put_payload, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.libro1.refresh_from_db()
        self.assertEqual(self.libro1.titulo, nuevo_titulo)
        
def test_eliminar_libro(self):
        cuenta_inicial=libro.objects.count()
        response=self.client.delete(self.libro2_url,format='json')
        self.assertEqual(response.status_code,status.HTTP_204_NO_CONTENT)
        self.assertEqual(libro.objects.count(),cuenta_inicial-1)

        response_get=self.client.get(self.libro2_url,format='json')
        self.assertEqual(response_get.status_code,status.HTTP_404_NOT_FOUND)
        