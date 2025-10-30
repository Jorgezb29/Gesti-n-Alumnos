from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

CARRERAS = [
    ('INFORMATICA', 'INFORMATICA'),
    ('ADMINISTRACION', 'ADMINISTRACION'),
    ('MECANICA', 'MECANICA'),
    ('CONSTRUCCION', 'CONSTRUCCION'),
    ('ROBOTICA', 'ROBOTICA'),
    ('CONTABILIDAD', 'CONTABILIDAD'),
]

class Alumno(models.Model):
    nombre = models.CharField(max_length=100)
    nota1 = models.DecimalField(max_digits=3, decimal_places=1,
                                validators=[MinValueValidator(1.0), MaxValueValidator(7.0)])
    nota2 = models.DecimalField(max_digits=3, decimal_places=1,
                                validators=[MinValueValidator(1.0), MaxValueValidator(7.0)])
    nota3 = models.DecimalField(max_digits=3, decimal_places=1,
                                validators=[MinValueValidator(1.0), MaxValueValidator(7.0)])
    fecha_ingreso = models.DateField()
    carrera = models.CharField(max_length=20, choices=CARRERAS)

    def promedio(self):
        return round((self.nota1 + self.nota2 + self.nota3) / 3, 1)

    def __str__(self):
        return f"{self.id} - {self.nombre}"
