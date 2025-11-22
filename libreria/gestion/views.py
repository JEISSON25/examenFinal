from django.shortcuts import render
from rest_framework import viewsets
from .models import *
from .serializers import AutorSerializer, librosSerailizer
from django_filters.rest_framework import DjangoFilterBackend

class AutorViewSet(viewsets.ModelViewSet):
    queryset = Autor.objects.all()
    serializer_class = AutorSerializer


class LibrosViewSet(viewsets.ModelViewSet):
    queryset = Libros.objects.all()
    serializer_class = librosSerailizer
    filter_backends = [DjangoFilterBackend] 
    filterset_fields = ['author']

# Create your views here.
