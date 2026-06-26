from django import forms
from .models import Tarea

class TareaForm(forms.ModelForm):
    class Meta:
        model = Tarea
        fields = ['titulo', 'descripcion', 'color', 'completada']
        widgets = {
            'titulo': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Título de la tarea',
            }),
            'descripcion': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Descripción (opcional)',
                'rows': 3,
            }),
            'color': forms.Select(attrs={
                'class': 'form-control',
            }),
            'completada': forms.CheckboxInput(attrs={
                'class': 'form-check-input',
            }),
        }
