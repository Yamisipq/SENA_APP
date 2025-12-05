from django.shortcuts import render, get_object_or_404
# Asegúrate de importar tu modelo Programa
from .models import Programa 
from django.db.models import Q # Necesitas Q para búsquedas complejas

# programas/views.py (función programas_list)

def programas_list(request):
    # 1. Obtener y filtrar programas... (mantener toda la lógica de filtros)
    programas = Programa.objects.all()
    # ... (lógica de filtros: query, nivel_filtro, modalidad_filtro) ...
    
    # Opcional: Calcular programas activos (esto es correcto, ya que 'estado' sí existe)
    programas_activos = programas.filter(estado='ACT').count()
    
    context = {
        'programas': programas,
        'programas_activos': programas_activos,
        # Establece un valor por defecto o un mensaje genérico para el cupo
        'total_cupos': 'Consulte oferta', 
    }

    return render(request, 'lista_programas.html', context)


def programa_detail(request, id):
    # Asegúrate de que esta vista funciona correctamente
    programa = get_object_or_404(Programa, id=id) 
    context = {
        'programa': programa, 
    }
    return render(request, 'detalles_programa.html', context)