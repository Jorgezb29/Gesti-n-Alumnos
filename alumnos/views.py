from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q
from django.contrib import messages
from .models import Alumno
from .forms import AlumnoForm

def listado(request):
    q = request.GET.get('q', '')
    alumnos = Alumno.objects.all()
    if q:
        alumnos = alumnos.filter(
            Q(nombre__icontains=q) | Q(carrera__icontains=q) | Q(id__icontains=q)
        )
    return render(request, 'alumnos/listado.html', {'alumnos': alumnos, 'q': q})

def crear_alumno(request):
    if request.method == 'POST':
        form = AlumnoForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Alumno agregado correctamente.")
            return redirect('alumnos:listado')
    else:
        form = AlumnoForm()
    return render(request, 'alumnos/form_alumno.html', {'form': form, 'accion': 'Agregar'})

def editar_alumno(request, pk):
    alumno = get_object_or_404(Alumno, pk=pk)
    if request.method == 'POST':
        form = AlumnoForm(request.POST, instance=alumno)
        if form.is_valid():
            form.save()
            messages.success(request, "Alumno modificado correctamente.")
            return redirect('alumnos:listado')
    else:
        form = AlumnoForm(instance=alumno)
    return render(request, 'alumnos/form_alumno.html', {'form': form, 'accion': 'Editar'})

def eliminar_alumno(request, pk):
    alumno = get_object_or_404(Alumno, pk=pk)
    if request.method == 'POST':
        alumno.delete()
        messages.success(request, "Alumno eliminado correctamente.")
        return redirect('alumnos:listado')
    return render(request, 'alumnos/confirm_delete.html', {'alumno': alumno})
