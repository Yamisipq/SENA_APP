from django.urls import path
from . import views

app_name = 'aprendices'

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('aprendices/', views.lista_aprendices, name='lista_aprendices'),
    path('aprendices/crear/', views.crear_aprendiz, name='crear_aprendiz'),
    path('aprendices/aprendiz/<int:id>/', views.detalle_aprendiz, name='detalle_aprendiz'),
    path('aprendices/<int:id>/editar/', views.editar_aprendiz, name='editar_aprendiz'),
    path('aprendices/<int:id>/eliminar/', views.eliminar_aprendiz, name='eliminar_aprendiz'),

    # Rutas legacy
    path('main/', views.main, name='main'),
    path('aprendiz/', views.aprendiz, name='aprendiz'),
    path('aprendiz/detalles/<int:id>/', views.detalles, name='detalles'),
]