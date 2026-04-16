from django.contrib import admin
from .models import Asistencia

admin.site.site_header = 'Project Administration'
admin.site.site_title = 'Project Admin'
admin.site.index_title = 'Administration'

# Register your models here.
admin.site.register(Asistencia)
