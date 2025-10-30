from django.contrib import admin
from .models import Alumno

@admin.register(Alumno)
class AlumnoAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre', 'carrera', 'fecha_ingreso', 'nota1', 'nota2', 'nota3', 'promedio')
    search_fields = ('nombre', 'carrera')
