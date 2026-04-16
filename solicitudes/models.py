from django.db import models

# Create your models here.

class Solicitud(models.Model):
    TIPO_CHOICES = [
        ('academica', 'Academic'),
        ('administrativa', 'Administrative'),
        ('tecnica', 'Technical'),
        ('otra', 'Other'),
    ]
    
    nombre_solicitante = models.CharField(max_length=150, verbose_name='Applicant name')
    documento_identidad = models.CharField(max_length=20, verbose_name='ID document')
    correo_electronico = models.EmailField(verbose_name='Email')
    telefono_contacto = models.CharField(max_length=15, verbose_name='Contact phone')  # Numérico, pero CharField para formatos
    tipo_solicitud = models.CharField(max_length=20, choices=TIPO_CHOICES, verbose_name='Request type')
    asunto = models.CharField(max_length=100, verbose_name='Subject')
    descripcion_detallada = models.TextField(verbose_name='Detailed description')
    fecha_solicitud = models.DateField(verbose_name='Request date')
    archivo_adjunto = models.FileField(upload_to='solicitudes/', blank=True, null=True, verbose_name='Attached file')

    class Meta:
        verbose_name = 'Request'
        verbose_name_plural = 'Requests'
