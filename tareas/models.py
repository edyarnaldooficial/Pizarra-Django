from django.db import models

class Tarea(models.Model):
    COLORES = [
        ('amarillo', 'Amarillo'),
        ('rosa', 'Rosa'),
        ('celeste', 'Celeste'),
        ('verde', 'Verde'),
        ('naranja', 'Naranja'),
        ('lila', 'Lila'),
        ('morado', 'Morado'),
        ('rojo', 'Rojo'),
    ]
    
    titulo = models.CharField(max_length=100)
    descripcion = models.TextField(blank=True)
    color = models.CharField(max_length=20, choices=COLORES, default='amarillo')
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    fecha_actualizacion = models.DateTimeField(auto_now=True)
    completada = models.BooleanField(default=False)
    
    class Meta:
        ordering = ['-fecha_creacion']
    
    def __str__(self):
        return self.titulo
