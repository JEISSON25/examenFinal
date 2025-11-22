from django.db import models

# Create your models here.
class Libro(models.Model):
    titulo =  models.CharField("Titulo", max_length=100)
    autor = models.CharField("Nombre del autor", max_length=50)
    isbn = models.CharField(max_length=20, unique=True) 
    fecha_publicacion = models.DateField(null=True, blank=True)
    stock = models.IntegerField("Stock", default=0)
     

    def __str__(self):
        return f"{self.titulo} - {self.autor} - {self.fecha_publicacion} "
