from django.urls import path
from . import views

urlpatterns = [
    path('', views.main, name='main'),
    path('aprendiz/', views.aprendiz, name='aprendiz'),
    path('aprendiz/detalles/<int:id>/', views.detalles, name='detalles'),
]