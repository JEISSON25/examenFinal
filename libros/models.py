from django.db import models

class Libro(models.Model):
    titulo = models.CharField(max_length=200)
    autor = models.CharField(max_length=100)
    fecha_publicacion = models.DateField()
    isbn = models.CharField(max_length=13, unique=True)
    stock = models.IntegerField(default=0)
    
    def __str__(self):
        return f" {self.titulo} ({self.autor})"
    
class meta:
    verbose_name='libro'
    verbose_name_plural='libros'