from django.urls import path
from . import views

app_name = 'cursos'

urlpatterns = [
    path('', views.cursos_list, name='listar'),
    path('<int:id>/', views.curso_detail, name='detalle'),
    path('<int:id>/aprendices/', views.curso_aprendices, name='aprendices'),
]
