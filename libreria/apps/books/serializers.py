from rest_framework import serializers
from .models import *

class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = "__all__"

    def validate_stock(self, value):
        if value < 0:
            raise serializers.ValidationError("El stock no puede ser negativo")
        return value
    
    def validate_publication_year(self, value):
        from datetime import datetime
        if value and value > datetime.now().year:
            raise serializers.ValidationError("El año de publicacion no es valido")
        return value 
            