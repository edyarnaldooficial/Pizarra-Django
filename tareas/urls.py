from django.urls import path
from . import views

urlpatterns = [
    path('', views.pizarra, name='pizarra'),
    path('crear/', views.crear_tarea, name='crear_tarea'),
    path('editar/<int:pk>/', views.editar_tarea, name='editar_tarea'),
    path('eliminar/<int:pk>/', views.eliminar_tarea, name='eliminar_tarea'),
    path('toggle/<int:pk>/', views.toggle_tarea, name='toggle_tarea'),
]
