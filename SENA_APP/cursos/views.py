from django.shortcuts import render, get_object_or_404
from .models import Curso


def cursos_list(request):
	"""Lista de cursos: similar a la lógica usada en otras apps.

	Pasa 'cursos' y 'total_cursos' al template.
	"""
	cursos = Curso.objects.select_related('programa', 'instructor_coordinador').all()
	context = {
		'cursos': cursos,
		'total_cursos': cursos.count(),
	}
	return render(request, 'lista_cursos.html', context)


def curso_detail(request, id):
	curso = get_object_or_404(Curso.objects.select_related('programa', 'instructor_coordinador'), id=id)
	context = {
		'curso': curso,
	}
	return render(request, 'detalles_cursos.html', context)


def curso_aprendices(request, id):
	"""Muestra la lista de aprendices inscritos en un curso determinado."""
	curso = get_object_or_404(Curso.objects.select_related('programa'), id=id)
	aprendices = curso.aprendices.all()
	context = {
		'curso': curso,
		'aprendices': aprendices,
	}
	return render(request, 'aprendices_por_curso.html', context)
