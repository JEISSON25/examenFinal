from django.contrib import admin
from .models import Libro

# Register your models here.

@admin.register(Libro)
class LibroAdmin(admin.ModelAdmin):
    list_display = ('id', 'titulo', 'autor', 'isbn', 'fecha_publicacion', 'stock')
    list_filter = ('autor',)
    search_fields = ('titulo', 'autor', 'isbn')

