from django.contrib import admin
from .models import Programa
# Register your models here.
@admin.register(Programa)
class ProgramaAdmin(admin.ModelAdmin):
    list_display = ('codigo', 'nombre', 'nivel_formacion', 'modalidad', 'duracion_meses', 'estado')
    search_fields = ('codigo', 'nombre', 'centro_formacion__nombre')
    list_filter = ('nivel_formacion', 'modalidad', 'duracion_meses', 'estado')
    ordering = ('nombre',)  