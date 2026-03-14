from django.contrib import admin
from .models import Libro
from .models import Categorias

admin.site.register(Libro)
admin.site.register(Categorias)