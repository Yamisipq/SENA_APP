from django.urls import path
from . import views # Asegúrate de que este 'views' esté importado

app_name = 'programas'

urlpatterns = [

    path('', views.programas_list, name='listar'),
 
    path('<int:id>/', views.programa_detail, name='detalle'),
    
    # 3. Tu vista principal (si aplica)
    # path('main/', views.main, name='main_dashboard'), 
]