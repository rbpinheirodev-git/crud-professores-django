from django.urls import path
from . import views 

urlpatterns = [
    # www.seusite.com/professores/listar/
    path('listar/', views.listar_professor, name='listar_professores'),
    
    # www.seusite.com/professores/create/
    path('create/', views.criar_professor, name='cadastrar_professores'),

    # www.seusite.com/professores/read/
    path('update/<int:id>/', views.descrever_professor, name='detalhar_professores'),

    # www.seusite.com/professores/update/
    path('update/<int:id>/', views.atualizar_professor, name='atualizar_professores'),

    # www.seusite.com/professores/delete/
    path('delete/<int:id>/', views.deletar_professor, name='desativar_professores'),   
] 