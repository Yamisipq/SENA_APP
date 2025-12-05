from django.urls import path
from . import views

urlpatterns = [
    path('', views.main, name='home'),
    path('aprendiz/', views.aprendiz, name='aprendiz'),
    path('aprendiz/detalles/<int:id>/', views.detalles, name='detalles'),
    path('aprendiz/crear/', views.AprendizCreateView.as_view(), name='crear'),
]