from django.urls import path
from . import views

app_name = 'instructores'

urlpatterns = [
    path('', views.listar_instructores, name='listar_ins'),
    
    path('<int:instructor_id>/', views.detalles_instructor, name='detalles_ins'),
    
]