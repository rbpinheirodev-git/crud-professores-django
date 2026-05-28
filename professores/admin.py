from django.contrib import admin
from .models import Professor

# =====================================================================
# ADMIN ACTION (Ações em Massa)
# Criando uma função de menu suspenso para manipulação de múltiplos registros de uma única vez
# =====================================================================
@admin.action(description='Ativar professores selecionados')
def ativar_professores(modelsadmin, request, queryset):
    queryset.update(status=True)

@admin.action(description='Desativar professores selecionados')
def desativar_professores(modelsadmin, request, queryset):
    queryset.update(status=False)


# =====================================================================
# CRUD - Registro e Customização
# o admin.register vincula a model ao painel e puxa os dados para a tela
# =====================================================================
@admin.register(Professor)
class ProfessorAdmin(admin.ModelAdmin): # AJUSTADO: de 'def' para 'class'
    
    # AJUSTADOS: hífens trocados por underlines (_)
    list_display = ('name', 'email', 'especialty', 'status')
    list_filter = ('status', 'especialty')
    search_fields = ('name', 'cpf')

    # AJUSTADO: de 'action' para 'actions' (no plural)
    actions = [ativar_professores, desativar_professores]

    # self - não é o registro que está sendo salvo, pois representa a própria classe.
    def save_model(self, request, obj, form, change):
        # RN - transforma em MAIÚSCULO e joga no objeto
        obj.name = obj.name.upper() # upper - para transformar as letras em maiúsculas
        
        # super() - garante que as alterações sejam salvas no BD (Obrigatório)
        super().save_model(request, obj, form, change)