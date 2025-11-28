from django.http import HttpResponse
from django.template import loader
from django.shortcuts import render
from .models import Aprendiz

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
  template = loader.get_template('main.html')
  return HttpResponse(template.render())

def inicio(request):
    total_aprendices = Aprendiz.objects.count()

    contexto = {
        "total_aprendices": total_aprendices,
        "total_instructores": 0,  # futuro
        "total_programas": 0,     # futuro
    }

    return render(request, "inicio.html", contexto)