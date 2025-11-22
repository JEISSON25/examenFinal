# from django.shortcuts import render
from .models import libro
from rest_framework import viewsets, serializers
from django_filters.rest_framework import DjangoFilterBackend

# Create your views here.

class libroSerializer(serializers.ModelSerializer):
    class Meta:
        model = libro
        fields = ['titulo', 'autor']
        
class libroViewSet(viewsets.ModelViewSet):
    queryset = libro.objects.all()
    serializer_class = libroSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['autor']