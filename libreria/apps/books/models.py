from django.db import models
from django.core.exceptions import ValidationError
from datetime import datatime


def validate_stock(value):
    if value < 0:
        raise ValidationError("El stock no puede ser negativo")
    
def validate_isbn_length(value):
    if len(value) not in (10, 13):
        raise ValidationError("El ISBN debe tener de 10 a 13 caracteres")


# Create your models here.
class Book (models.Model):
    title = models.CharField(max_length=255, verbose_name="Titulo")
    author = models.CharField(max_length=255, verbose_name="Autor")
    isbn = models.CharField(max_length=13, unique=True, verbose_name="ISBN", validators=[validate_isbn_length])
    publi_year = models.PositiveIntegerField(null=True, blank=True, verbose_name="Año de publicacion")
    stock = models.IntegerField(verbose_name="Stock disponible", validators=[validate_stock])
    created_at = models.DateTimeField(auto_now_add=True)
    update_at = models.DateTimeField(auto_now_add=True)

    
    class Meta:
        ordering = ["id"]
        verbose_name = "Libro"
        verbose_name_plural = "Libros"

    def __str__(self):
        return f'{self.title} - {self.author}'    
    
    def validateYear(self):
        current_year = datatime.now().year

        if self.publi_year and (self.publi_year > current_year):
            raise ValidationError("El año de publicacion no puede ser mayor al año actual")