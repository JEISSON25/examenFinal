from django.shortcuts import render

from .models import Libro
from .serializers import LibroSerializer
from rest_framework import viewsets
from rest_framework.pagination import PageNumberPagination
from rest_framework.filters import SearchFilter


class LibroPaginacion(PageNumberPagination):
    page_size = 10

class LibroVistaSet(viewsets.ModelViewSet):
    queryset = Libro.objects.all().order_by('id')
    serializer_class = LibroSerializer
    pagination_class = LibroPaginacion

    filter_backends = [SearchFilter]
    search_fields = ['autor']