from rest_framework import serializers
from .models import Libro

class LibroSerializer(serializers.ModelSerializer):
    class Meta:
        model = Libro
        fields = ['id', 'titulo', 'autor', 'fecha_publicacion', 'isbn', 'stock']

        def validar_stock(self, valor):
            if valor < 0:
                raise serializers.ValidationError("El stock no puede ser negativo.")
            return valor