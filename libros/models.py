from django.db import models

class Autor(models.Model):
    nombre = models.CharField(max_length=200)
    email = models.EmailField(unique=True)
    fecha_nacimiento = models.DateField()

    def __str__(self):
        """Representación en texto del objeto"""
        return self.nombre


class Libro(models.Model):
    titulo = models.CharField(max_length=200)
    autor = models.ForeignKey(Autor, on_delete=models.CASCADE, related_name='libros')
    isbn = models.CharField(max_length=13, unique=True)
    fecha_publicacion = models.DateField()

    def __str__(self):
        """Representación en texto del objeto"""
        return self.titulo

    # Create your models here.