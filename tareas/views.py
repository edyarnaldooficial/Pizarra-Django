from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from .models import Tarea
from .forms import TareaForm

def _contexto_pizarra():
    return {
        'tareas_pendientes': Tarea.objects.filter(completada=False),
        'tareas_completadas': Tarea.objects.filter(completada=True),
        'form': TareaForm(),
    }

def pizarra(request):
    return render(request, 'pizarra.html', _contexto_pizarra())

def crear_tarea(request):
    if request.method == 'POST':
        form = TareaForm(request.POST)
        if form.is_valid():
            tarea = form.save()
            if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
                return JsonResponse({
                    'id': tarea.id,
                    'titulo': tarea.titulo,
                    'descripcion': tarea.descripcion,
                    'color': tarea.color,
                    'completada': tarea.completada
                })
            return redirect('pizarra')
    contexto = _contexto_pizarra()
    contexto['form'] = form if request.method == 'POST' else contexto['form']
    return render(request, 'pizarra.html', contexto)

def editar_tarea(request, pk):
    tarea = get_object_or_404(Tarea, pk=pk)
    if tarea.completada:
        return redirect('pizarra')

    if request.method == 'POST':
        form = TareaForm(request.POST, instance=tarea)
        if form.is_valid():
            tarea = form.save()
            if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
                return JsonResponse({
                    'id': tarea.id,
                    'titulo': tarea.titulo,
                    'descripcion': tarea.descripcion,
                    'color': tarea.color,
                    'completada': tarea.completada
                })
            return redirect('pizarra')
    else:
        form = TareaForm(instance=tarea)
    return render(request, 'editar_tarea.html', {'form': form, 'tarea': tarea})

def eliminar_tarea(request, pk):
    tarea = get_object_or_404(Tarea, pk=pk)
    if request.method == 'POST':
        tarea.delete()
        if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
            return JsonResponse({'success': True})
        return redirect('pizarra')
    return render(request, 'eliminar_tarea.html', {'tarea': tarea})

def toggle_tarea(request, pk):
    tarea = get_object_or_404(Tarea, pk=pk)
    tarea.completada = not tarea.completada
    tarea.save()
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return JsonResponse({'completada': tarea.completada})
    return redirect('pizarra')
