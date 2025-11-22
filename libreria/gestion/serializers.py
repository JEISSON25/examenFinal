from .models import *
from rest_framework import serializers

class AutorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Autor
        fields= '__all__'

class librosSerailizer(serializers.ModelSerializer):
    class Meta:
        model = Libros
        fields= '__all__'