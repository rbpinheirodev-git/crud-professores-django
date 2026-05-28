from django.shortcuts import render
from django.http import HttpResponse, JsonResponse
from .models import Professor
import json 

# 1. LISTAR PROFESSORES
def listar_professor(request):
    if request.method == 'GET':
        professores = Professor.objects.all()
        dados = []
        for professor_unico in professores: # Alterado o nome da variável para minúsculo para não confundir com a Model
            dados.append({
                'id': professor_unico.id,
                'name': professor_unico.name,
                'email': professor_unico.email,
                'especialty': professor_unico.especialty,
                'status': professor_unico.status
            })
        return JsonResponse(dados, safe=False) # Corrigido para retornar a lista 'dados' com safe=False

# 2. CRIAR PROFESSOR
def criar_professor(request):
    if request.method == "POST":
        dados_postman = json.loads(request.body)

        novo_professor = Professor(
            name = dados_postman.get('nome'),
            cpf = dados_postman.get('cpf'),
            email = dados_postman.get('email'),
            telephone = dados_postman.get('telefone'),
            especialty = dados_postman.get('especialidade'),
            hiring = dados_postman.get('hiring_date'),
            status = dados_postman.get('status')
        )

        novo_professor.save()

        # Corrigido: Agora o return está na indentação certa dentro do IF
        return JsonResponse({"status": "Cadastro realizado com sucesso!"}, status=201)

# 3. DETALHAR PROFESSOR
def descrever_professor(request, id):
    if request.method == 'GET':
        try:
            detalhar_professor = Professor.objects.get(id=id)
        except Professor.DoesNotExist:
            return JsonResponse({"erro": "Cadastro não localizado"}, status=404) 

        # Corrigido: Toda essa parte veio para dentro do bloco do IF
        dados_professor = {
            "id" : detalhar_professor.id,
            "nome" : detalhar_professor.name,
            "cpf" : detalhar_professor.cpf,
            "telefone" : detalhar_professor.telephone,
            "especialidade" : detalhar_professor.especialty,
            "status" : detalhar_professor.status
        }

        return JsonResponse(dados_professor)

# 4. ATUALIZAR PROFESSOR
def atualizar_professor(request, id):
    if request.method == 'PUT':
        dados_postman = json.loads(request.body) # Corrigido o alinhamento
        
        try:
            att_professor = Professor.objects.get(id=id)
        except Professor.DoesNotExist:
            return JsonResponse({"erro": "Cadastro não localizado"}, status=404) 

        # Corrigido: Toda essa parte veio para dentro do bloco do IF
        att_professor.name = dados_postman.get('nome')
        att_professor.email = dados_postman.get('email')
        att_professor.telephone = dados_postman.get('telefone')
        att_professor.especialty = dados_postman.get('especialidade')
        att_professor.status = dados_postman.get('status')

        att_professor.save()

        return JsonResponse({"status": "Cadastro updated com sucesso!"})

# 5. DESATIVAR PROFESSOR (SOFT DELETE)
def deletar_professor(request, id):
    if request.method == 'PATCH':
        try:
            # Corrigido de .obj para .objects
            desativar_professor = Professor.objects.get(id=id)
        except Professor.DoesNotExist:
            # Corrigido o fechamento das chaves do dicionário antes do status
            return JsonResponse({"erro":"Cadastro não localizado"}, status=404)

        # Corrigido: Toda essa parte veio para dentro do bloco do IF
        desativar_professor.status = False
        desativar_professor.save()

        return JsonResponse({"status":"Cadastro desativado com sucesso!"})