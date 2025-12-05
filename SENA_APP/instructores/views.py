from django.shortcuts import render, get_object_or_404
from .models import Instructor
from aprendices.models import Aprendiz

def listar_instructores(request):
    """Muestra una lista de todos los instructores activos."""
    instructores = Instructor.objects.filter(activo=True).order_by('nombre')
    
    context = {
        'instructores': instructores,
        'titulo_pagina': 'Listado de Instructores SENA',
    }
    return render(request, 'instructores/listar_ins.html', context)

def detalles_instructor(request, instructor_id):
    instructor = get_object_or_404(Instructor, pk=instructor_id) 
    
    context = {
        'instructor': instructor, 
        'titulo_pagina': f'Detalle: {instructor.nombre}',
    }
    return render(request, 'instructores/detalles_ins.html', context)