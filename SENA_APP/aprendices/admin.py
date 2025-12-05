from django.contrib import admin
from .models import Aprendiz

@admin.register(Aprendiz)
class AprendizAdmin(admin.ModelAdmin):
    list_display = ('documento_identidad', 'nombre', 'apellido', 'telefono', 'ciudad', 'programa')
    search_fields = ('nombre', 'apellido', 'documento_identidad', 'correo')
    list_filter = ('ciudad', 'programa')
    ordering = ('apellido', 'nombre')