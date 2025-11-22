from rest_framework.routers import DefaultRouter
from .views import AutorViewSet, LibrosViewSet

router = DefaultRouter()


router.register(r'Autor', AutorViewSet, basename='autor')
router.register(r'Libros', LibrosViewSet, basename= 'libros')

urlpatterns = router.urls

