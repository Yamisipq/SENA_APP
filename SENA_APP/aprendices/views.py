from django.http import HttpResponse
from django.template import loader
from django.shortcuts import render
from .models import Aprendiz
from programas.models import Programa
from cursos.models import Curso
from instructores.models import Instructor

from .forms import AprendizForm
from django.views import generic
from django.urls import reverse_lazy
from django.contrib import messages

# Create your views here.
def aprendiz(request):
    aprendix = Aprendiz.objects.all().values()
    template= loader.get_template('lista_aprendices.html')
    context = {
        'aprendix': aprendix,
    }
    return HttpResponse(template.render(context, request))

def detalles(request, id):
    aprendix = Aprendiz.objects.get(id=id)
    template= loader.get_template('detalles.html')
    context = {
        'aprendix': aprendix,
    }
    return HttpResponse(template.render(context, request))

def main(request):
    aprendices = Aprendiz.objects.all()
    programas = Programa.objects.all()
    cursos = Curso.objects.all()
    instructores = Instructor.objects.all()

    contexto = {
        "aprendices": aprendices,
        "programas": programas,
        "total_programas": programas.count(),
        "instructores": instructores,
        "cursos": cursos,
        "total_cursos": cursos.count(),
    }

    return render(request, "main.html", contexto)

class AprendizCreateView(generic.CreateView):
    model = Aprendiz
    form_class = AprendizForm
    template_name = 'aprendiz_form.html'
    success_url = reverse_lazy('aprendiz:lista_aprendices')
    
    def form_valid(self, form):
        """Mostrar mensaje de éxito al crear el aprendiz"""
        messages.success(
            self.request,
            f'El aprendiz {form.instance.nombre_apellido()} ha sido registrado exitosamente.'
    )
        return super().form_valid(form)

    def form_invalid(self, form):
        """Mostrar mensaje de error si el formulario es inválido"""
        messages.error(
            self.request,
            'Por favor, corrija los errores en el formulario.'
    )
        return super().form_invalid(form)

class AprendizUpdateView(generic.UpdateView):
    """Vista para actualizar un aprendiz existente"""
    model = Aprendiz
    form_class = AprendizForm
    template_name = 'editar_aprendiz.html'
    success_url = reverse_lazy('aprendiz:lista_aprendices')
    pk_url_kwarg = 'aprendiz_id'
    
    def form_valid(self, form):
        """Mostrar mensaje de éxito al actualizar"""
        messages.success(
            self.request,
            f'El aprendiz {form.instance.nombre_apellido()} ha sido actualizado exitosamente.'
        )
        return super().form_valid(form)
    
    def form_invalid(self, form):
        """Mostrar mensaje de error si el formulario es inválido"""
        messages.error(
            self.request,
            'Por favor, corrija los errores en el formulario.'
        )
        return super().form_invalid(form)

class AprendizDeleteView(generic.DeleteView):
    """Vista para eliminar un aprendiz"""
    model = Aprendiz
    template_name = 'eliminar_aprendiz.html'
    success_url = reverse_lazy('aprendiz:lista_aprendices')
    pk_url_kwarg = 'aprendiz_id'
    
    def delete(self, request, *args, **kwargs):
        """Mostrar mensaje de éxito al eliminar"""
        aprendiz = self.get_object()
        messages.success(
            request,
            f'El aprendiz {aprendiz.nombre_apellido()} ha sido eliminado exitosamente.'
        )
        return super().delete(request, *args, **kwargs)