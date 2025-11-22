from django.db import models
from django.core.exceptions import ValidationError


class Autor(models.Model):
    idautor= models.CharField(max_length=15, unique=True)
    nombreAT= models.CharField(max_length=200)
    lpublicados = models.IntegerField(null=True, blank=True, default=0)
    
    def __str__(self):
        return self.nombreAT
    

def ValidacionStok(value):
    if value < 0:
        raise ValidationError("el stock esta vacio")


class Libros(models.Model):
    isbn = models.CharField(max_length=15, unique=True)
    titulo= models.CharField(max_length=50)
    Publi= models.DateField()
    stock= models.IntegerField(validators=[ValidacionStok])
    author= models.ForeignKey(Autor, on_delete=models.CASCADE, related_name="Libros")
# Create your models here.
    def __str__(self):
        return self.titulo