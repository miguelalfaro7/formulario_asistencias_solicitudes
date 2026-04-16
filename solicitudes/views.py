from django.shortcuts import render
from .forms import SolicitudForm

def solicitud_form(request):
    success = False
    if request.method == 'POST':
        form = SolicitudForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            success = True
            form = SolicitudForm()  # Reset form
        else:
            print("Errores en formulario de solicitud:", form.errors)
            print("Datos POST:", request.POST)
            print("Datos FILES:", request.FILES)
    else:
        form = SolicitudForm()
    return render(request, 'solicitudes/form.html', {'form': form, 'success': success})
