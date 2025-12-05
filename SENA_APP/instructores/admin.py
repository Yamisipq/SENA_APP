from django.contrib import admin
from .models import Instructor

@admin.register(Instructor)
class InstructorAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'documento', 'especialidad', 'nivel_formacion', 'experiencia', 'activo')
    search_fields = ('nombre', 'documento', 'correo', 'especialidad')
    list_filter = ('nivel_formacion', 'activo', 'ciudad', 'tipo_doc')
    ordering = ('nombre',)