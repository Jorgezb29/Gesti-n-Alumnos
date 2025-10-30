from django import forms
from .models import Alumno

class AlumnoForm(forms.ModelForm):
    fecha_ingreso = forms.DateField(
        input_formats=['%d-%m-%Y'],
        widget=forms.DateInput(format='%d-%m-%Y', attrs={'class': 'form-control', 'placeholder': 'dd-mm-aaaa'})
    )

    class Meta:
        model = Alumno
        fields = ['nombre', 'nota1', 'nota2', 'nota3', 'fecha_ingreso', 'carrera']
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control'}),
            'nota1': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.1', 'min': '1', 'max': '7'}),
            'nota2': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.1', 'min': '1', 'max': '7'}),
            'nota3': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.1', 'min': '1', 'max': '7'}),
            'carrera': forms.Select(attrs={'class': 'form-select'}),
        }
