"""
Parche para Django 5.1 + Python 3.14
Soluciona el problema con 'super' object has no attribute 'dicts'
"""
import sys
import django.template.context as context_module

# Guardar el método original __copy__
original_context_processor_copy = context_module.BaseContext.__copy__

def patched_copy(self):
    """Versión parcheada de __copy__ compatible con Python 3.14.

    Evita llamar a __init__ de subclasses como RequestContext usando
    object.__new__ y copia los atributos relevantes.
    """
    # Crear instancia sin llamar a __init__ (evita requerir 'request')
    duplicate = object.__new__(self.__class__)

    # Copiar el __dict__ si existe (atributos de instancia)
    if hasattr(self, '__dict__'):
        try:
            duplicate.__dict__.update(self.__dict__)
        except Exception:
            # Si no se puede actualizar, ignoramos y continuamos
            pass

    # Asegurar que 'dicts' exista y sea una copia superficial
    if hasattr(self, 'dicts'):
        try:
            duplicate.dicts = self.dicts[:]
        except Exception:
            duplicate.dicts = list(getattr(self, 'dicts', []))
    else:
        duplicate.dicts = []

    return duplicate

# Aplicar el parche
context_module.BaseContext.__copy__ = patched_copy

print("✓ Parche Django 5.1 + Python 3.14 aplicado exitosamente")
