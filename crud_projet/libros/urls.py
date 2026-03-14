from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista_libros, name='lista_libros'),
    path('<int:pk>/', views.detalle_libro, name='detalle_libro'),
    path('crear/', views.crear_libro, name='crear_libro'),
    path('<int:pk>/editar/', views.actualizar_libro, name='actualizar_libro'),
    path('<int:pk>/eliminar/', views.eliminar_libro, name='eliminar_libro'),
    
]