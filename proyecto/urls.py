
from django.contrib import admin
from django.urls import path,include
from rest_framework import routers
from libros.views import LibroVistaSet

router = routers.DefaultRouter()
router.register(r'libros', LibroVistaSet)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include(router.urls)),
]


