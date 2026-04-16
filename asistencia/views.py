from django.shortcuts import render
from .forms import AsistenciaForm

def asistencia_form(request):
    success = False
    if request.method == 'POST':
        form = AsistenciaForm(request.POST)
        if form.is_valid():
            form.save()
            success = True
            form = AsistenciaForm()  # Reset form
        else:
            print("Errores en formulario de asistencia:", form.errors)
            print("Datos POST:", request.POST)
    else:
        form = AsistenciaForm()
    return render(request, 'asistencia/form.html', {'form': form, 'success': success})
