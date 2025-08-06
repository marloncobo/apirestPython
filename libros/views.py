#from django.shortcuts import render
from rest_framework import viewsets
from .models import Autor, Libro
from .serializers import AutorSerializer, LibroSerializer


class AutorViewSet(viewsets.ModelViewSet):
    """
    API endpoint que permite realizar operaciones CRUD en autores.
    """
    queryset = Autor.objects.all()
    serializer_class = AutorSerializer


class LibroViewSet(viewsets.ModelViewSet):
    """
    API endpoint que permite realizar operaciones CRUD en libros.
    """
    queryset = Libro.objects.all()
    serializer_class = LibroSerializer
# Create your views here.
