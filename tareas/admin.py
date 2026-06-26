from django.contrib import admin
from .models import Tarea

@admin.register(Tarea)
class TareaAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'color', 'completada', 'fecha_creacion')
    list_filter = ('color', 'completada', 'fecha_creacion')
    search_fields = ('titulo', 'descripcion')
    ordering = ['-fecha_creacion']
