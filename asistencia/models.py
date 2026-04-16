from django.db import models

# Create your models here.

class Asistencia(models.Model):
    nombre_completo = models.CharField(max_length=150, verbose_name='Full name')
    documento_identidad = models.CharField(max_length=20, verbose_name='ID document')  # Asumiendo alfanumérico
    correo_electronico = models.EmailField(verbose_name='Email')
    fecha_asistencia = models.DateField(verbose_name='Attendance date')
    hora_ingreso = models.TimeField(verbose_name='Check-in time')
    hora_salida = models.TimeField(verbose_name='Check-out time')
    presente = models.BooleanField(verbose_name='Present')
    observaciones = models.TextField(blank=True, null=True, verbose_name='Notes')

    class Meta:
        verbose_name = 'Attendance'
        verbose_name_plural = 'Attendances'
