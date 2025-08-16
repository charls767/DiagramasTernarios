# ternary_app/views.py

import os
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.http import JsonResponse
from django.conf import settings
from django.http import HttpResponse

from .models import TernaryDiagram
from .forms import TernaryDiagramForm, QuickPointForm
from .utils import generar_diagrama_ternario
from .utils import generar_diagrama_ternario
import csv
from .utils import generar_diagrama_ternario, procesar_csv_a_texto

from django.forms import formset_factory
from .forms import PointForm

def home(request):
    """Vista principal con lista de diagramas"""
    diagramas = TernaryDiagram.objects.all().order_by('-created_at')
    return render(request, 'ternary_app/home.html', {'diagramas': diagramas})
PointFormSet = formset_factory(PointForm, extra=3)  # Mostrar 3 campos por defecto

def crear_diagrama(request):
    if request.method == 'POST':
        form = TernaryDiagramForm(request.POST, request.FILES)
        if form.is_valid():
            diagram = form.save(commit=False)

            # Leer los puntos desde el campo oculto
            puntos_texto = request.POST.get('points_data', '')
            if not puntos_texto:
                messages.error(request, 'Debe añadir al menos una serie de puntos.')
                return render(request, 'ternary_app/crear_diagrama.html', {'form': form})

            diagram.points_data = puntos_texto
            diagram.save()

            try:
                image_url = generar_diagrama_ternario(diagram)
                diagram.save()
                messages.success(request, 'Diagrama creado correctamente.')
                return redirect('ver_diagrama', diagram_id=diagram.id)
            except Exception as e:
                diagram.delete()
                messages.error(request, f'Error al generar el diagrama: {str(e)}')
    else:
        form = TernaryDiagramForm()

    return render(request, 'ternary_app/crear_diagrama.html', {'form': form})
def ver_diagrama(request, diagram_id):
    """Vista para ver un diagrama específico"""
    diagram = get_object_or_404(TernaryDiagram, id=diagram_id)
    points = diagram.get_points_list()

    context = {
        'diagram': diagram,
        'points': points,
        'points_count': len(points)
    }

    return render(request, 'ternary_app/ver_diagrama.html', context)

def eliminar_diagrama(request, diagram_id):
    """Vista para eliminar un diagrama"""
    diagram = get_object_or_404(TernaryDiagram, id=diagram_id)
    if request.method == 'POST':
        diagram.delete()
        messages.success(request, 'Diagrama eliminado exitosamente')
        return redirect('home')
    return render(request, 'ternary_app/confirmar_eliminacion.html', {'diagram': diagram})

def validar_punto(request):
    """Vista AJAX para validar que los puntos sumen 1"""
    if request.method == 'POST':
        try:
            a = float(request.POST.get('a', 0))
            b = float(request.POST.get('b', 0))
            c = float(request.POST.get('c', 0))

            suma = a + b + c
            valido = abs(suma - 1.0) < 0.001  # Tolerancia por error flotante

            return JsonResponse({
                'valido': valido,
                'suma': suma,
                'mensaje': 'Válido' if valido else f'La suma es {suma:.3f}, debe ser 1.0'
            })
        except ValueError:
            return JsonResponse({'valido': False, 'mensaje': 'Valores inválidos'})

    return JsonResponse({'valido': False, 'mensaje': 'Método no permitido'})
def editar_diagrama(request, diagram_id):
    diagram = get_object_or_404(TernaryDiagram, id=diagram_id)

    if request.method == 'POST':
        form = TernaryDiagramForm(request.POST, instance=diagram)
        if form.is_valid():
            diagram = form.save()
            try:
                image_url = generar_diagrama_ternario(diagram)
                diagram.save()
                messages.success(request, 'Diagrama actualizado correctamente')
                return redirect('ver_diagrama', diagram_id=diagram.id)
            except Exception as e:
                messages.error(request, f'Error al generar el nuevo diagrama: {str(e)}')
    else:
        form = TernaryDiagramForm(instance=diagram)

    return render(request, 'ternary_app/editar_diagrama.html', {'form': form, 'diagram': diagram})


def exportar_csv(request, diagram_id):
    diagram = get_object_or_404(TernaryDiagram, id=diagram_id)
    points = diagram.get_points_list()

    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = f'attachment; filename="{diagram.title}.csv"'

    writer = csv.writer(response)
    writer.writerow(['A', 'B', 'C'])  # encabezados
    for a, b, c in points:
        writer.writerow([a, b, c])

    return response