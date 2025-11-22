from django.db import models

# Create your models here.
class libro(models.Model):
    titulo = models.CharField(max_length=200)
    autor = models.CharField(max_length=100)

    def __str__(self):
        return f'{self.titulo} by {self.autor}'