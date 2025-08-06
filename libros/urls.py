from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import AutorViewSet, LibroViewSet

# Configuramos un router para REST Framework
# Esto generará automáticamente las rutas CRUD para nuestros modelos
router = DefaultRouter()
router.register(r'autores', AutorViewSet)
router.register(r'libros', LibroViewSet)

urlpatterns = [
    # Incluimos todas las URLs generadas por el router
    path('', include(router.urls)),
]