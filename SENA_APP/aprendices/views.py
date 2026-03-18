from django.shortcuts import get_object_or_404, redirect, render
from .forms import AprendizForm
from .models import Aprendiz

def inicio(request):
    total_aprendices = Aprendiz.objects.count()
    contexto = {
        'total_aprendices': total_aprendices,
        'total_instructores': 0,
        'total_programas': 0,
    }
    return render(request, 'main.html', contexto)

def lista_aprendices(request):
    aprendices = Aprendiz.objects.all().order_by('id')
    return render(request, 'lista_aprendices.html', {'aprendices': aprendices, 'aprendix': aprendices})

def detalle_aprendiz(request, id):
    aprendiz = get_object_or_404(Aprendiz, id=id)
    return render(request, 'detalles.html', {'aprendiz': aprendiz, 'aprendix': aprendiz})

def crear_aprendiz(request):
    if request.method == 'POST':
        form = AprendizForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('aprendices:lista_aprendices')
    else:
        form = AprendizForm()

    return render(request, 'form_aprendiz.html', {'form': form, 'accion': 'Crear'})


def editar_aprendiz(request, id):
    aprendiz = get_object_or_404(Aprendiz, id=id)
    if request.method == 'POST':
        form = AprendizForm(request.POST, instance=aprendiz)
        if form.is_valid():
            form.save()
            return redirect('aprendices:lista_aprendices')
    else:
        form = AprendizForm(instance=aprendiz)

    return render(request, 'form_aprendiz.html', {'form': form, 'accion': 'Editar', 'aprendiz': aprendiz})


def eliminar_aprendiz(request, id):
    aprendiz = get_object_or_404(Aprendiz, id=id)
    if request.method == 'POST':
        aprendiz.delete()
        return redirect('aprendices:lista_aprendices')

    return render(request, 'confirmar_eliminar.html', {'aprendiz': aprendiz})


# Vistas legacy para no romper enlaces existentes.
def aprendiz(request):
    return lista_aprendices(request)


def detalles(request, id):
    return detalle_aprendiz(request, id)


def main(request):
    return inicio(request)