from django.db import models

class Categorias(models.Model):
    nombre = models.CharField(max_length=100)

    def __str__(self):
        return self.nombre

class Libro(models.Model):
    titulo = models.CharField(max_length=200)
    autor = models.CharField(max_length=100)
    descripcion = models.TextField()
    fecha_publicacion = models.DateField()
    categoria = models.ForeignKey(Categorias, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return self.titulo